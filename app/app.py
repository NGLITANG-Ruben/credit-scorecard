"""Credit scorecard web portal and REST API."""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

import pandas as pd
from flask import Flask, jsonify, render_template, request

from src.codes import LABELS
from src.scoring import FEATURES, score_applicant

from extras import extras, save_simulation

app = Flask(__name__)

app.register_blueprint(extras)
train = pd.read_csv(ROOT / "data" / "processed" / "train.csv")

# Average points per variable: the reference used to explain a result
AVERAGE = pd.DataFrame(
    [score_applicant(r)["points"] for r in train.to_dict("records")]
).mean()

NUMERIC = {c: (int(train[c].min()), int(train[c].max()))
           for c in FEATURES if c not in LABELS}
NAMES = {c: c.replace("_", " ").capitalize() for c in FEATURES}
NAMES["amount"] = "Amount (DM)"
NAMES["duration"] = "Duration (months)"

def validate(data):
    applicant, errors = {}, []
    for col in FEATURES:
        try:
            value = int(str(data.get(col, "")))
        except ValueError:
            errors.append(f"{NAMES[col]}: a whole number is required.")
            continue
        if col in LABELS and value not in LABELS[col]:
            errors.append(f"{NAMES[col]}: unknown choice.")
        elif col in NUMERIC and not NUMERIC[col][0] <= value <= NUMERIC[col][1]:
            low, high = NUMERIC[col]
            errors.append(f"{NAMES[col]}: must be between {low} and {high}.")
        applicant[col] = value
    return applicant, errors

def explain(result):
    factors = [(NAMES[c], round(p - AVERAGE[c])) for c, p in result["points"].items()]
    return sorted(factors, key=lambda f: f[1])

@app.route("/", methods=["GET", "POST"])
def index():
    result, factors, errors = None, [], []
    if request.method == "POST":
        applicant, errors = validate(request.form)
        if not errors:
            result = score_applicant(applicant)
            save_simulation(result)
            factors = explain(result)
    return render_template("index.html", features=FEATURES, labels=LABELS,
                           names=NAMES, numeric=NUMERIC, form=request.form,
                           result=result, factors=factors, errors=errors)

@app.post("/api/v1/score")
def api_score():
    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify(errors=["A JSON object is required."]), 400
    applicant, errors = validate(data)
    if errors:
        return jsonify(errors=errors), 400
    return jsonify(score_applicant(applicant))

if __name__ == "__main__":
    app.run(debug=True)  # debug mode for local development only