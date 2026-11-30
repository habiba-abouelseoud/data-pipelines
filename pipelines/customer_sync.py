
"""Customer sync: joins CRM customers with billing accounts."""
import pandas as pd


def normalize_email_column(df: pd.DataFrame, column_name: str) -> pd.DataFrame:
    df[column_name] = df[column_name].apply(lambda e: e.strip().lower() if pd.notna(e) else e)
    return df


def sync(crm_path: str, billing_path: str) -> pd.DataFrame:
    crm = pd.read_csv(crm_path)
    crm = normalize_email_column(crm, "email")
    crm = crm.drop_duplicates(subset=["email"], keep="first") # Deduplicate CRM customers by email
    billing = pd.read_csv(billing_path)
    billing = normalize_email_column(billing, "email") # Normalize billing emails
    billing = billing.drop_duplicates(subset=["email"], keep="first") # Deduplicate billing accounts by email
    return crm.merge(billing, on="email", how="left")


if __name__ == "__main__":
    result = sync("data/customers_crm.csv", "data/customers_billing.csv")
    print(result)
