"""Split the data into train (70%) and test (30%) sets."""
import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("data/processed/credit.csv")
train, test = train_test_split(df, test_size=0.3, stratify=df["bad"], random_state=42)

train.to_csv("data/processed/train.csv", index=False)
test.to_csv("data/processed/test.csv", index=False)
print(train.shape, test.shape, train["bad"].mean(), test["bad"].mean())