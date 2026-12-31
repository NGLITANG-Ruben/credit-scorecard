"""History (SQLite) and glossary pages."""
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Blueprint, render_template

extras = Blueprint("extras", __name__)
DB_PATH = Path(__file__).with_name("history.db")

GLOSSARY = {
    "Default": "The borrower fails to repay as agreed.",
    "Probability of default (PD)": "Estimated chance that a borrower will default.",
    "Scorecard": "A table that turns applicant characteristics into points.",
    "Weight of Evidence (WoE)": "Shows whether a group is safer or riskier than average.",
    "Information Value (IV)": "Measures how useful a variable is.",
    "Cut-off": "The score limit used to make a decision.",
    "AUC": "How well the model ranks bad applicants above good ones.",
    "Overfitting": "Better results on training data than on new data.",
}

def query(sql, params=()):
    with closing(sqlite3.connect(DB_PATH)) as con, con:
        con.execute("CREATE TABLE IF NOT EXISTS simulations ("
                    "created TEXT DEFAULT CURRENT_TIMESTAMP, "
                    "score INTEGER, pd REAL, decision TEXT)")
        return con.execute(sql, params).fetchall()

def save_simulation(result):
    query("INSERT INTO simulations (score, pd, decision) VALUES (?, ?, ?)",
          (result["score"], result["pd"], result["decision"]))

@extras.route("/history")
def history():
    rows = query("SELECT * FROM simulations ORDER BY rowid DESC LIMIT 50")
    return render_template("history.html", rows=rows)

@extras.route("/glossary")
def glossary():
    return render_template("glossary.html", terms=GLOSSARY)