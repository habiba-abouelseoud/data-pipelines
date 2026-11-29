# data-pipelines

Batch pipelines owned by the Data Engineering team.

| Pipeline | What it does |
|---|---|
| `pipelines/daily_sales.py` | Reads raw orders and writes a per-day revenue summary |
| `pipelines/customer_sync.py` | Joins CRM customers with billing accounts |

## Run
```bash
pip install -r requirements.txt
python -m pipelines.daily_sales data/sample_sales.csv
pytest
```
