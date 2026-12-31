"""Turn an application into a score, a probability of default and a decision."""
import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent.parent
RULES = json.loads((ROOT / "models" / "binning.json").read_text())
BUNDLE = joblib.load(ROOT / "models" / "scorecard.joblib")
FEATURES = BUNDLE["features"]
COEFS = dict(zip(FEATURES, BUNDLE["model"].coef_[0]))
INTERCEPT = BUNDLE["model"].intercept_[0]

FACTOR = 20 / np.log(2)                # 20 points double the odds
OFFSET = 600 - FACTOR * np.log(50)     # 600 points = odds of 50 to 1
ACCEPT_SCORE, REVIEW_SCORE = 534, 507  # PD of about 1/6 and 1/3

def bin_label(col, value):
    rule = RULES[col]
    if rule["type"] == "numeric":
        bins = [-np.inf] + rule["edges"] + [np.inf]
        return str(pd.cut([value], bins)[0])
    return rule["mapping"].get(str(int(value)))

def score_applicant(applicant):
    points, logit = {}, INTERCEPT
    for col in FEATURES:
        woe = RULES[col]["woe"].get(bin_label(col, applicant[col]), 0.0)
        logit += COEFS[col] * woe
        share = INTERCEPT / len(FEATURES)
        points[col] = int(round(OFFSET / len(FEATURES) - FACTOR * (COEFS[col] * woe + share)))
    score = sum(points.values())
    pd_default = 1 / (1 + np.exp(-logit))
    if score >= ACCEPT_SCORE:
        decision = "Accept"
    elif score >= REVIEW_SCORE:
        decision = "Review"
    else:
        decision = "Reject"
    return {"score": score, "pd": float(pd_default), "decision": decision, "points": points}