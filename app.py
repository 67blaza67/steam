"""Informační systém o hrách a jejich hodnocení – Flask + SQLite."""
import sqlite3
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
DATABAZE = Path(__file__).parent / "databaze.db"


def initialize_db():
    db = sqlite3.connect(DATABAZE)
    db.execute("PRAGMA foreign_keys = ON")
    hra_exists = db.execute(
        "SELECT 1 FROM sqlite_master WHERE type = 'table' AND name = 'hra'"
    ).fetchone()
    db.executescript(
        (Path(__file__).parent / "schema.sql").read_text(encoding="utf-8")
    )
    if hra_exists is None:
        db.executescript(
            (Path(__file__).parent / "data.sql").read_text(encoding="utf-8")
        )
    db.commit()
    db.close()


initialize_db()


def get_db():
    db = sqlite3.connect(DATABAZE)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


@app.route("/")
def index():
    db = get_db()
    hry = db.execute(
        """
        SELECT h.id,
               h.nazev,
               h.zanr,
               h.dostupna,
               h.demo,
               ROUND(AVG(hod.doporucuje) * 100, 1) AS prumerne_hodnoceni,
               COUNT(hod.id) AS pocet_hodnoceni
        FROM hra AS h
        LEFT JOIN hodnoceni AS hod ON hod.hra_id = h.id
        GROUP BY h.id, h.nazev, h.zanr, h.dostupna, h.demo
        ORDER BY h.nazev
        """
    ).fetchall()
    db.close()
    return render_template("index.html", hry=hry)


@app.route("/hra/<int:hra_id>")
def hra(hra_id):
    db = get_db()
    hra = db.execute(
        """
        SELECT h.*,
        ROUND(AVG(hod.doporucuje) * 100, 1) AS prumerne_hodnoceni,
        COUNT(hod.id) AS pocet_hodnoceni
        FROM hra AS h
        LEFT JOIN hodnoceni AS hod ON hod.hra_id = h.id
        WHERE h.id = ?
        GROUP BY h.id
        """,
        (hra_id,),
    ).fetchone()

    if hra is None:
        db.close()
        abort(404)

    hodnoceni = db.execute(
        """
        SELECT doporucuje, pocet_hodin, obsahuje_text
        FROM hodnoceni
        WHERE hra_id = ?
        ORDER BY id
        """,
        (hra_id,),
    ).fetchall()
    db.close()
    return render_template("hra.html", hra=hra, hodnoceni=hodnoceni)


@app.route("/rating", methods=["GET", "POST"])
def rating():
    db = get_db()
    if request.method == "POST":
        hra_id = request.form.get("hra_id", "")
        doporucuje = request.form.get("doporucuje")
        pocet_hodin = request.form.get("pocet_hodin", "").strip()
        pocet_hodin = int(pocet_hodin) if pocet_hodin else None
        obsahuje_text = 1 if request.form.get("obsahuje_text") else 0
        db.execute(
            "INSERT INTO hodnoceni (hra_id, doporucuje, pocet_hodin, obsahuje_text) VALUES (?, ?, ?, ?)",
            (hra_id, doporucuje, pocet_hodin, obsahuje_text),
        )
        db.commit()

    hry = db.execute(
        "SELECT id, nazev FROM hra ORDER BY nazev"
    ).fetchall()
    db.close()
    return render_template("rating.html", hry=hry)

@app.route("/add_game", methods=["GET", "POST"])
def add_game():
    db = get_db()
    if request.method == "POST":
        nazev = request.form.get("nazev", "").strip()
        zanr = request.form.get("zanr", "").strip()
        dostupna = 1 if request.form.get("dostupna") else 0
        demo = 1 if request.form.get("demo") else 0

        if not nazev or not zanr:
            db.close()
            return render_template(
                "add_game.html",
                error="Název a žánr jsou povinné.",
            )

        db.execute(
            "INSERT INTO hra (nazev, zanr, dostupna, demo) VALUES (?, ?, ?, ?)",
            (nazev, zanr, dostupna, demo),
        )
        db.commit()
        db.close()
        return redirect(url_for("index"))

    db.close()
    return render_template("add_game.html")

if __name__ == "__main__":
    app.run(debug=True)
