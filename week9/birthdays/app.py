import sqlite3
from contextlib import closing
from datetime import date
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
app.config["DATABASE"] = Path(__file__).with_name("birthdays.db")


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not 1 <= len(name) <= 100:
            abort(400, "Enter a name between 1 and 100 characters.")
        try:
            month = int(request.form.get("month", ""))
            day = int(request.form.get("day", ""))
            date(2000, month, day)
        except ValueError:
            abort(400, "Enter a valid month and day.")

    with closing(sqlite3.connect(app.config["DATABASE"])) as db, db:
        db.execute(
            "CREATE TABLE IF NOT EXISTS birthdays "
            "(id INTEGER PRIMARY KEY, name TEXT NOT NULL, month INTEGER NOT NULL, day INTEGER NOT NULL)"
        )
        if request.method == "POST":
            db.execute("INSERT INTO birthdays (name, month, day) VALUES (?, ?, ?)", (name, month, day))
            return redirect(url_for("index"), code=303)
        birthdays = db.execute("SELECT name, month, day FROM birthdays ORDER BY month, day, name").fetchall()
    return render_template("index.html", birthdays=birthdays)
