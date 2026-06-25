import pandas as pd

# Load processed dataset
df = pd.read_csv("data/processed/master_dataset.csv")

print("Dataset shape:", df.shape)
print("Fraud %:", df["is_fraud"].mean() * 100)

print("\n--- Fraud vs Non-Fraud Comparison ---\n")

comparison = df.groupby("is_fraud").mean(numeric_only=True)

print(comparison)
