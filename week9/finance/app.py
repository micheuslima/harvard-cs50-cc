import os
import secrets
import sqlite3
from contextlib import closing
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
from functools import wraps
from pathlib import Path

from flask import Flask, redirect, render_template, request, session, url_for
from werkzeug.security import check_password_hash, generate_password_hash

try:
    from helpers import lookup
except ModuleNotFoundError as error:
    if error.name != "helpers":
        raise
    lookup = None

app = Flask(__name__)
app.secret_key = os.environ.get("FINANCE_SECRET_KEY") or secrets.token_hex(32)
app.config["DATABASE"] = Path(__file__).with_name("finance.db")
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


def connect():
    db = sqlite3.connect(app.config["DATABASE"])
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    db.executescript("""
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY,
            username TEXT NOT NULL UNIQUE,
            hash TEXT NOT NULL,
            cash NUMERIC NOT NULL DEFAULT 10000.00
        );
        CREATE TABLE IF NOT EXISTS trades (
            id INTEGER PRIMARY KEY,
            user_id INTEGER NOT NULL REFERENCES users(id),
            symbol TEXT NOT NULL,
            shares INTEGER NOT NULL CHECK (shares <> 0),
            price_cents INTEGER NOT NULL CHECK (price_cents > 0),
            created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
        );
        CREATE INDEX IF NOT EXISTS trades_user_symbol ON trades(user_id, symbol);
    """)
    return db


def login_required(view):
    @wraps(view)
    def protected(*args, **kwargs):
        if "user_id" not in session:
            return redirect(url_for("login"))
        return view(*args, **kwargs)
    return protected


def apology(message, status=400):
    return render_template("finance.html", page="error", message=message), status


def get_quote(symbol):
    if not symbol:
        return None
    if lookup is None:
        fallback = {"AAPL": ("Apple", 19000), "NFLX": ("Netflix", 11000),
                    "MSFT": ("Microsoft", 42000)}
        entry = fallback.get(symbol)
        return {"symbol": symbol, "name": entry[0], "price": entry[1]} if entry else None

    entry = lookup(symbol)
    if not entry:
        return None
    try:
        price = Decimal(str(entry["price"]))
        if not price.is_finite() or price <= 0:
            return None
        cents = int((price * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
    except (InvalidOperation, KeyError, ValueError):
        return None
    if cents < 1:
        return None
    return {"symbol": entry["symbol"], "name": entry["name"], "price": cents}


@app.template_filter("usd")
def usd(cents):
    return f"${Decimal(cents) / 100:,.2f}"


def portfolio(db, user_id):
    return db.execute(
        """SELECT symbol, SUM(shares) AS shares FROM trades
           WHERE user_id = ? GROUP BY symbol HAVING SUM(shares) > 0 ORDER BY symbol""",
        (user_id,),
    ).fetchall()


@app.route("/register", methods=["GET", "POST"])
def register():
    if request.method == "GET":
        return render_template("finance.html", page="register")
    username = request.form.get("username", "").strip()
    password = request.form.get("password", "")
    if not username or not password or password != request.form.get("confirmation"):
        return apology("Enter a username and two matching passwords.")
    password_hash = generate_password_hash(password)
    with closing(connect()) as db, db:
        try:
            user_id = db.execute("INSERT INTO users (username, hash) VALUES (?, ?)",
                                 (username, password_hash)).lastrowid
        except sqlite3.IntegrityError:
            return apology("Username already exists.")
    session.clear()
    session["user_id"] = user_id
    return redirect(url_for("index"))


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "GET":
        return render_template("finance.html", page="login")
    with closing(connect()) as db:
        user = db.execute("SELECT id, hash FROM users WHERE username = ?",
                          (request.form.get("username", "").strip(),)).fetchone()
    if not user or not check_password_hash(user["hash"], request.form.get("password", "")):
        return apology("Invalid username or password.", 403)
    session.clear()
    session["user_id"] = user["id"]
    return redirect(url_for("index"))


@app.route("/logout", methods=["GET", "POST"])
def logout():
    session.clear()
    return redirect(url_for("login"))


@app.route("/")
@login_required
def index():
    user_id = session["user_id"]
    with closing(connect()) as db:
        cash = db.execute("SELECT CAST(ROUND(cash * 100) AS INTEGER) FROM users WHERE id = ?",
                          (user_id,)).fetchone()[0]
        rows = portfolio(db, user_id)
    holdings = []
    for row in rows:
        quote_data = get_quote(row["symbol"])
        if quote_data is None:
            return apology(f"Quote unavailable for {row['symbol']}.", 503)
        holdings.append(dict(quote_data, shares=row["shares"], total=row["shares"] * quote_data["price"]))
    return render_template("finance.html", page="index", holdings=holdings, cash=cash,
                           total=cash + sum(holding["total"] for holding in holdings))


@app.route("/quote", methods=["GET", "POST"])
@login_required
def quote():
    price = None
    if request.method == "POST":
        price = get_quote(request.form.get("symbol", "").strip().upper())
        if price is None:
            return apology("Enter a valid stock symbol.")
    return render_template("finance.html", page="quote", price=price)


def trade(direction):
    user_id = session["user_id"]
    if request.method == "GET":
        with closing(connect()) as db:
            holdings = portfolio(db, user_id) if direction == "sell" else []
        return render_template("finance.html", page=direction, holdings=holdings)

    raw_shares = request.form.get("shares", "").strip()
    if not raw_shares.isascii() or not raw_shares.isdigit() or len(raw_shares) > 9:
        return apology("Enter a positive whole number of shares.")
    amount = int(raw_shares)
    if amount < 1:
        return apology("Enter a positive whole number of shares.")
    data = get_quote(request.form.get("symbol", "").strip().upper())
    if data is None:
        return apology("Enter a valid stock symbol.")

    symbol = data["symbol"]
    price = data["price"]
    shares = amount if direction == "buy" else -amount
    with closing(connect()) as db, db:
        db.execute("BEGIN IMMEDIATE")
        cash = db.execute("SELECT CAST(ROUND(cash * 100) AS INTEGER) FROM users WHERE id = ?",
                          (user_id,)).fetchone()[0]
        new_cash = cash - shares * price
        if new_cash < 0:
            return apology("Insufficient cash.")
        if shares < 0:
            owned = db.execute(
                "SELECT COALESCE(SUM(shares), 0) FROM trades WHERE user_id = ? AND symbol = ?",
                (user_id, symbol),
            ).fetchone()[0]
            if owned < amount:
                return apology("You do not own that many shares.")
        db.execute("UPDATE users SET cash = ? / 100.0 WHERE id = ?", (new_cash, user_id))
        db.execute("INSERT INTO trades (user_id, symbol, shares, price_cents) VALUES (?, ?, ?, ?)",
                   (user_id, symbol, shares, price))
    return redirect(url_for("index"))


@app.route("/buy", methods=["GET", "POST"])
@login_required
def buy():
    return trade("buy")


@app.route("/sell", methods=["GET", "POST"])
@login_required
def sell():
    return trade("sell")


@app.route("/history")
@login_required
def history():
    with closing(connect()) as db:
        transactions = db.execute(
            "SELECT * FROM trades WHERE user_id = ? ORDER BY id DESC", (session["user_id"],)
        ).fetchall()
    return render_template("finance.html", page="history", transactions=transactions)


@app.context_processor
def market_status():
    return {"offline_market": lookup is None}
