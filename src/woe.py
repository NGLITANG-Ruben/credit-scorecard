"""WoE binning and Information Value, learned on the training set only."""
import json
import numpy as np
import pandas as pd

train = pd.read_csv("data/processed/train.csv")
test = pd.read_csv("data/processed/test.csv")

EXCLUDED = ["bad", "personal_status_sex", "foreign_worker"]
EDGES = {
    "duration": [12, 24, 36],
    "age": [25, 35, 45],
    "amount": train["amount"].quantile([0.25, 0.5, 0.75]).tolist(),
}

def fit_rule(col):
    if col in EDGES:
        return {"type": "numeric", "edges": EDGES[col]}
    share = train[col].value_counts(normalize=True)
    rare = share[share < 0.05]
    target = "rare" if rare.sum() >= 0.05 else str(share.idxmax())
    mapping = {str(v): (target if v in rare.index else str(v)) for v in share.index}
    return {"type": "categorical", "mapping": mapping}

def apply_rule(series, rule):
    if rule["type"] == "numeric":
        bins = [-np.inf] + rule["edges"] + [np.inf]
        return pd.cut(series, bins).astype(str)
    return series.astype(str).map(rule["mapping"])

rules, iv = {}, {}
train_woe, test_woe = train[["bad"]].copy(), test[["bad"]].copy()

for col in train.columns.drop(EXCLUDED):
    rule = fit_rule(col)
    groups = apply_rule(train[col], rule)
    table = pd.crosstab(groups, train["bad"]) + 0.5  # avoids log(0)
    dist_good = table[0] / table[0].sum()
    dist_bad = table[1] / table[1].sum()
    woe = np.log(dist_good / dist_bad)
    iv[col] = ((dist_good - dist_bad) * woe).sum()
    rule["woe"] = woe.to_dict()
    rules[col] = rule
    train_woe[col] = groups.map(rule["woe"])
    test_woe[col] = apply_rule(test[col], rule).map(rule["woe"]).fillna(0)

iv_table = pd.Series(iv, name="IV").sort_values(ascending=False)
print(iv_table.round(3))

iv_table.to_csv("docs/iv_table.csv", index_label="variable")
train_woe.to_csv("data/processed/train_woe.csv", index=False)
test_woe.to_csv("data/processed/test_woe.csv", index=False)
with open("models/binning.json", "w") as f:
    json.dump(rules, f, indent=2)