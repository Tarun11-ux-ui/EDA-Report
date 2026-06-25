def create_features(df):

    # Transaction count per account
    df['txn_count_account'] = df.groupby('account_id')['transaction_amount'].transform('count')

    # Avg amount per account
    df['avg_amount_account'] = df.groupby('account_id')['transaction_amount'].transform('mean')

    # Amount deviation
    df['amount_deviation'] = df['transaction_amount'] - df['avg_amount_account']

    # Unique counterparties
    df['unique_counterparties'] = df.groupby('account_id')['counterparty_id'].transform('nunique')

    # Transactions per hour
    df['txn_per_hour'] = df.groupby(['account_id', 'hour'])['transaction_amount'].transform('count')

    return df
