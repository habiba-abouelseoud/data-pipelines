อำอำอำ"""Customer sync: joins CRM customers with billing accounts."""
import pandas as pd


def normalize_customers(df: pd.DataFrame) -> pd.DataFrame:
    # Ensure email is treated as string; handle NaN values as empty strings.
    df["email"] = df["email"].apply(lambda e: str(e).strip().lower() if pd.notna(e) else '')
    return df


def sync(crm_path: str, billing_path: str) -> pd.DataFrame:
    crm = normalize_customers(pd.read_csv(crm_path))
    billing = pd.read_csv(billing_path)
    return crm.merge(billing, on="customer_name", how="left")


if __name__ == "__main__":
    result = sync("data/customers_crm.csv", "data/customers_billing.csv")
    print(result)
