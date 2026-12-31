"""Load the South German Credit data and save a clean CSV."""
import pandas as pd

RAW_PATH = "data/raw/SouthGermanCredit.asc"
OUTPUT_PATH = "data/processed/credit.csv"

# Original German names replaced by English names, in file order
COLUMNS = [
    "status", "duration", "credit_history", "purpose", "amount",
    "savings", "employment_duration", "installment_rate",
    "personal_status_sex", "other_debtors", "present_residence",
    "property", "age", "other_installment_plans", "housing",
    "number_credits", "job", "people_liable", "telephone",
    "foreign_worker", "credit_risk",
]

df = pd.read_csv(RAW_PATH, sep=r"\s+")
df.columns = COLUMNS

# Original target: 1 = good, 0 = bad. We predict default: 1 = bad
df["bad"] = 1 - df["credit_risk"]
df = df.drop(columns="credit_risk")

df.to_csv(OUTPUT_PATH, index=False)

print("Shape:", df.shape)
print("Default rate:", df["bad"].mean())
print("Missing values:", df.isna().sum().sum())
print(df.head())