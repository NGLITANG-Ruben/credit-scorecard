"""Score the test set and summarise the decisions."""
import pandas as pd
from scoring import score_applicant

test = pd.read_csv("data/processed/test.csv")
results = [score_applicant(row) for row in test.to_dict("records")]

for key in ["score", "pd", "decision"]:
    test[key] = [r[key] for r in results]
test.to_csv("data/processed/test_scored.csv", index=False)

summary = test.groupby("decision")["bad"].agg(applications="count", default_rate="mean")
print(summary.round(3))
print("\nExample:", results[0])