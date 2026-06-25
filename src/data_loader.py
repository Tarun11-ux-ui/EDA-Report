import pandas as pd
import glob

def load_transactions(path):
    files = glob.glob(path + "/transactions_part_*.csv")
    df_list = [pd.read_csv(file) for file in files]
    transactions = pd.concat(df_list, ignore_index=True)
    return transactions

def load_static_tables(path):
    accounts = pd.read_csv(path + "/accounts.csv")
    customers = pd.read_csv(path + "/customers.csv")
    linkage = pd.read_csv(path + "/customer_account_linkage.csv")
    products = pd.read_csv(path + "/product_details.csv")
    labels = pd.read_csv(path + "/train_labels.csv")
    
    return accounts, customers, linkage, products, labels
