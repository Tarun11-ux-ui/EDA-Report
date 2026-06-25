from src.data_loader import load_transactions, load_static_tables
from src.data_merger import merge_all
from src.preprocessing import preprocess
from src.eda import fraud_distribution, amount_analysis, time_analysis
from src.feature_engineering import create_features
import os

# Debug start
print('DEBUG: Starting main pipeline')

# Create folders
os.makedirs("reports/figures", exist_ok=True)
os.makedirs("data/processed", exist_ok=True)

# Load data
transactions = load_transactions("data/raw")
accounts, customers, linkage, products, labels = load_static_tables("data/raw")

# Merge
df = merge_all(transactions, accounts, customers, linkage, labels)

# Preprocess
df = preprocess(df)

# Run EDA
fraud_distribution(df)
amount_analysis(df)
time_analysis(df)

# Feature Engineering
df = create_features(df)

# Save processed file
df.to_csv("data/processed/master_dataset.csv", index=False)

print("Pipeline completed successfully!")
print("Final shape:", df.shape)
print("Fraud %:", df['is_fraud'].mean() * 100)
