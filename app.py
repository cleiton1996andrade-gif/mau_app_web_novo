from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

app = Flask(__name__)

DATABASE = "database.db"

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

@app.route("/")
def index():
    conn = get_db_connection()
    items = conn.execute("SELECT * FROM processos").fetchall()
    conn.close()
    return render_template("index.html", items=items)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        nome = request.form["nome"]
        numero_processo = request.form["numero_processo"]
        data_inicial = request.form["data_inicial"]
        prazo_final = request.form["prazo_final"]

        conn = get_db_connection()
        conn.execute("INSERT INTO processos (nome, numero_processo, data_inicial, prazo_final) VALUES (?, ?, ?, ?)",
                     (nome, numero_processo, data_inicial, prazo_final))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))
    return render_template("add.html")

@app.route("/edit/<int:id>", methods=["GET", "POST"])
def edit(id):
    conn = get_db_connection()
    item = conn.execute("SELECT * FROM processos WHERE id = ?", (id,)).fetchone()

    if request.method == "POST":
        nome = request.form["nome"]
        numero_processo = request.form["numero_processo"]
        data_inicial = request.form["data_inicial"]
        prazo_final = request.form["prazo_final"]

        conn.execute("UPDATE processos SET nome=?, numero_processo=?, data_inicial=?, prazo_final=? WHERE id=?",
                     (nome, numero_processo, data_inicial, prazo_final, id))
        conn.commit()
        conn.close()
        return redirect(url_for("index"))

    conn.close()
    return render_template("edit.html", item=item)

@app.route("/delete/<int:id>")
def delete(id):
    conn = get_db_connection()
    conn.execute("DELETE FROM processos WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect(url_for("index"))

def init_db():
    conn = get_db_connection()
    conn.execute("""
        CREATE TABLE IF NOT EXISTS processos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nome TEXT NOT NULL,
            numero_processo TEXT NOT NULL,
            data_inicial TEXT NOT NULL,
            prazo_final TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()

if __name__ == "__main__":
    init_db()
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)