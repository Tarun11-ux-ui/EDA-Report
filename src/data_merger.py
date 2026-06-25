def merge_all(transactions, accounts, customers, linkage, labels):
    
    # Merge transactions with accounts
    df = transactions.merge(accounts, on="account_id", how="left")
    
    # Merge linkage (connect customers to accounts)
    df = df.merge(linkage, on="account_id", how="left")
    
    # Merge customers
    df = df.merge(customers, on="customer_id", how="left")
    
    # Merge fraud labels and rename is_mule to is_fraud
    labels = labels.rename(columns={'is_mule': 'is_fraud'})
    df = df.merge(labels[['account_id', 'is_fraud']], on="account_id", how="left")
    
    return df
