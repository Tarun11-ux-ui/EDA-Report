import pandas as pd

def preprocess(df):

    column_aliases = {
        'transaction_timestamp': 'transaction_time',
        'amount': 'transaction_amount',
    }

    for source, target in column_aliases.items():
        if source in df.columns and target not in df.columns:
            df = df.rename(columns={source: target})

    required_columns = ['transaction_time', 'transaction_amount', 'is_fraud']
    missing_columns = [column for column in required_columns if column not in df.columns]
    if missing_columns:
        missing_display = ", ".join(missing_columns)
        raise KeyError(f"Missing required preprocessing columns: {missing_display}")

    # Convert timestamp
    df['transaction_time'] = pd.to_datetime(df['transaction_time'])

    # Extract time features
    df['hour'] = df['transaction_time'].dt.hour
    df['day'] = df['transaction_time'].dt.day
    df['month'] = df['transaction_time'].dt.month

    # Fill missing fraud labels
    df['is_fraud'] = df['is_fraud'].fillna(0)

    return df
