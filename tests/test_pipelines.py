import pandas as pd

from pipelines.customer_sync import normalize_customers, sync
from pipelines.daily_sales import daily_summary, load_sales


def test_iso_dates_are_parsed(tmp_path):
    path = tmp_path / "sales.csv"
    path.write_text("order_id,order_date,amount\n1,2026-11-01,10.0\n")
    df = load_sales(str(path))
    assert df["order_date"].iloc[0].year == 2026


def test_duplicate_orders_are_counted_once(tmp_path):
    path = tmp_path / "sales.csv"
    path.write_text(
        "order_id,order_date,amount\n"
        "1,2026-11-01,10.0\n"
        "1,2026-11-01,10.0\n"
        "2,2026-11-01,5.0\n"
    )
    summary = daily_summary(load_sales(str(path)))
    assert summary["revenue"].iloc[0] == 15.0
    assert summary["orders"].iloc[0] == 2


def test_empty_file_returns_empty_summary(tmp_path):
    path = tmp_path / "sales.csv"
    path.write_text("")
    summary = daily_summary(load_sales(str(path)))
    assert summary.empty


def test_missing_email_does_not_crash():
    df = pd.DataFrame(
        {"customer_id": [1, 2], "customer_name": ["A", "B"], "email": [" A@X.COM ", None]}
    )
    out = normalize_customers(df)
    assert out["email"].iloc[0] == "a@x.com"


def test_sync_matches_customers_by_id(tmp_path):
    crm = tmp_path / "crm.csv"
    billing = tmp_path / "billing.csv"
    crm.write_text("customer_id,customer_name,email\n1,Mona,a@x.com\n2,Mona,b@x.com\n")
    billing.write_text("customer_id,customer_name,plan\n1,Mona,premium\n2,Mona,basic\n")
    result = sync(str(crm), str(billing))
    assert len(result) == 2
