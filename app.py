
import sqlite3
from flask import Flask, jsonify, render_template

app = Flask(__name__)

DATABASE = "coffee.db"


def get_db():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def initialize_database():
    conn = get_db()

    conn.execute("""
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            votes INTEGER NOT NULL DEFAULT 0
        )
    """)

    count = conn.execute(
        "SELECT COUNT(*) FROM items"
    ).fetchone()[0]

    if count == 0:
        coffees = [
            ("Espresso",),
            ("Cappuccino",),
            ("Latte",),
            ("Americano",),
            ("Mocha",),
            ("Cold Coffee",)
        ]

        conn.executemany(
            "INSERT INTO items (name) VALUES (?)",
            coffees
        )

    conn.commit()
    conn.close()


@app.route("/")
def home():
    return render_template("index.html")


@app.route("/items", methods=["GET"])
def get_items():
    conn = get_db()

    items = conn.execute(
        "SELECT * FROM items ORDER BY votes DESC, id ASC"
    ).fetchall()

    conn.close()

    return jsonify([dict(item) for item in items])


@app.route("/items/<int:item_id>/vote", methods=["POST"])
def vote(item_id):
    conn = get_db()

    cursor = conn.execute(
        "UPDATE items SET votes = votes + 1 WHERE id = ?",
        (item_id,)
    )

    conn.commit()

    if cursor.rowcount == 0:
        conn.close()
        return jsonify({"error": "Item not found"}), 404

    item = conn.execute(
        "SELECT * FROM items WHERE id = ?",
        (item_id,)
    ).fetchone()

    conn.close()

    return jsonify(dict(item))


if __name__ == "__main__":
    initialize_database()
    app.run(debug=True)
