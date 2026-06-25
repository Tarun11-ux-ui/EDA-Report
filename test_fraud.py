from src.data_loader import load_transactions, load_static_tables
from src.data_merger import merge_all
from src.preprocessing import preprocess

# Load data
print("Loading data...")
transactions = load_transactions("data/raw")
accounts, customers, linkage, products, labels = load_static_tables("data/raw")

# Merge
print("Merging...")
df = merge_all(transactions, accounts, customers, linkage, labels)

# Preprocess
print("Preprocessing...")
df = preprocess(df)

# Check fraud percentage
fraud_count = df['is_fraud'].sum()
total_count = len(df)
fraud_pct = (fraud_count / total_count * 100) if total_count > 0 else 0

print(f"Total records: {total_count}")
print(f"Fraud records: {fraud_count}")
print(f"Fraud %: {fraud_pct:.2f}%")
