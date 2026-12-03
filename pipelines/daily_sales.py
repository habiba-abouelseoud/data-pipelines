"""Daily sales pipeline: reads raw orders and writes a per-day revenue summary."""
import sys
from datetime import datetime
from pandas.errors import EmptyDataError
from pathlib import Path

import pandas as pd

DATE_FORMAT = "%d/%m/%Y"
OUTPUT_PATH = Path("output/daily_summary.csv")


EXPECTED_SALES_COLUMNS = ["order_id", "order_date", "amount"]

def load_sales(path: str) -> pd.DataFrame:
    try:
        df = pd.read_csv(path)
    except EmptyDataError:
        return pd.DataFrame(columns=EXPECTED_SALES_COLUMNS)
    df["order_date"] = df["order_date"].apply(lambda d: datetime.strptime(d, DATE_FORMAT))
    return df


def daily_summary(df: pd.DataFrame) -> pd.DataFrame:
    summary = df.groupby(df["order_date"].dt.date).agg(
        orders=("order_id", "count"),
        revenue=("amount", "sum"),
    )
    summary["avg_order_value"] = summary["revenue"] / summary["orders"]
    return summary.reset_index()


def main(path: str) -> None:
    df = load_sales(path)
    summary = daily_summary(df)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    summary.to_csv(OUTPUT_PATH, index=False)
    print(f"Wrote {len(summary)} rows to {OUTPUT_PATH}")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "data/sample_sales.csv")
