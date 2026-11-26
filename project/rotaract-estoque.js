const path = require("node:path");
const { DatabaseSync } = require("node:sqlite");

const usage = [
    "Uso:",
    "  node rotaract-estoque.js entrada <item> <quantidade>",
    "  node rotaract-estoque.js saida <item> <quantidade>",
    "  node rotaract-estoque.js estoque",
    "  node rotaract-estoque.js historico",
    "Use aspas para nomes com espaços."
].join("\n");

function main(args, filename) {
    const [action, rawName, rawQuantity] = args;
    const movement = action === "entrada" || action === "saida";
    const report = action === "estoque" || action === "historico";
    if ((!movement && !report) || args.length !== (movement ? 3 : 1)) {
        throw new Error(usage);
    }
    const name = movement ? rawName.trim().replace(/\s+/g, " ") : "";
    const quantity = Number(rawQuantity);
    if (movement && (!name || name.length > 100 || !/^[1-9]\d*$/.test(rawQuantity)
        || !Number.isSafeInteger(quantity))) {
        throw new Error("Informe um item de até 100 caracteres e uma quantidade inteira positiva.");
    }

    const database = new DatabaseSync(filename);
    try {
        database.exec(
            "CREATE TABLE IF NOT EXISTS movements (" +
            "id INTEGER PRIMARY KEY, item TEXT NOT NULL, label TEXT NOT NULL, " +
            "quantity INTEGER NOT NULL CHECK (quantity <> 0), " +
            "recorded_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP)"
        );
        if (movement) {
            saveMovement(database, name, action === "entrada" ? quantity : -quantity);
            return;
        }
        const query = action === "estoque"
            ? "SELECT MIN(label) AS item, SUM(quantity) AS saldo FROM movements " +
              "GROUP BY item HAVING SUM(quantity) > 0 ORDER BY item"
            : "SELECT id, label AS item, quantity AS movimento, recorded_at AS UTC " +
              "FROM movements ORDER BY id DESC";
        const rows = database.prepare(query).all();
        if (rows.length) {
            console.table(rows);
        } else {
            console.log("Nenhum registro.");
        }
    } finally {
        database.close();
    }
}

function saveMovement(database, name, delta) {
    const key = name.toLocaleLowerCase("pt-BR");
    database.exec("BEGIN IMMEDIATE");
    try {
        const row = database.prepare(
            "SELECT COALESCE(SUM(quantity), 0) AS balance FROM movements WHERE item = ?"
        ).get(key);
        const newBalance = row.balance + delta;
        if (newBalance < 0) {
            throw new Error("Estoque insuficiente. Saldo disponível: " + row.balance + ".");
        }
        if (!Number.isSafeInteger(newBalance)) {
            throw new Error("Quantidade acima do limite suportado.");
        }
        database.prepare("INSERT INTO movements (item, label, quantity) VALUES (?, ?, ?)")
            .run(key, name, delta);
        database.exec("COMMIT");
        console.log(name + ": saldo " + newBalance);
    } catch (error) {
        database.exec("ROLLBACK");
        throw error;
    }
}

if (require.main === module) {
    const filename = process.env.ROTARACT_ESTOQUE_DB || path.join(__dirname, "rotaract-estoque.db");
    try {
        main(process.argv.slice(2), filename);
    } catch (error) {
        console.error(error.message);
        process.exitCode = 1;
    }
}
