import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

def fraud_distribution(df):
    sns.countplot(x='is_fraud', data=df)
    plt.title("Fraud Distribution")
    plt.savefig("reports/figures/fraud_distribution.png")
    plt.close()

def amount_analysis(df):
    sns.boxplot(x='is_fraud', y='transaction_amount', data=df)
    plt.title("Amount vs Fraud")
    plt.savefig("reports/figures/amount_vs_fraud.png")
    plt.close()

def time_analysis(df):
    sns.countplot(x='hour', hue='is_fraud', data=df)
    plt.title("Fraud by Hour")
    plt.savefig("reports/figures/fraud_by_hour.png")
    plt.close()
