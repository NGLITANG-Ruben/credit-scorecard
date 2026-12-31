"""Train and evaluate the logistic regression scorecard."""
import joblib
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import roc_auc_score, roc_curve
from sklearn.model_selection import StratifiedKFold, cross_val_score

train = pd.read_csv("data/processed/train_woe.csv")
test = pd.read_csv("data/processed/test_woe.csv")
iv = pd.read_csv("docs/iv_table.csv", index_col="variable")["IV"]

features = iv[iv >= 0.02].index.tolist()
cv = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

# Compare with and without age (training set only)
for name, cols in [("with age", features),
                   ("without age", [c for c in features if c != "age"])]:
    auc = cross_val_score(LogisticRegression(), train[cols], train["bad"],
                          cv=cv, scoring="roc_auc")
    print(f"CV AUC {name}: {auc.mean():.3f} (+/- {auc.std():.3f})")
features.remove("age")  # sensitive and adds almost nothing (CV AUC 0.812 vs 0.811)

model = LogisticRegression().fit(train[features], train["bad"])

print("\nCoefficients:")
print(pd.Series(model.coef_[0], index=features).round(3))

for name, data in [("Train", train), ("Test", test)]:
    pd_hat = model.predict_proba(data[features])[:, 1]
    auc = roc_auc_score(data["bad"], pd_hat)
    fpr, tpr, _ = roc_curve(data["bad"], pd_hat)
    print(f"\n{name}: AUC={auc:.3f}  Gini={2 * auc - 1:.3f}  KS={max(tpr - fpr):.3f}")

joblib.dump({"model": model, "features": features}, "models/scorecard.joblib")