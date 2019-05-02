# ewbc-crm-leads-reporting-2019

First internal analytics prototype I built for **East West Bridge Centre**.
It automated what was previously done manually in Excel — collecting leads and
payments, cleaning duplicates, and producing simple daily funnel reports.

## Tech stack (2019)
- Python 3.7
- pandas 1.0
- SQLite (for demo) / PostgreSQL 11 (in prod)

## What it does
1. Imports raw CSVs → SQLite (`leads_raw`, `payments_raw`).
2. Deduplicates by normalized email + phone.
3. Aggregates daily counts and conversion rate.
4. Exports daily metrics as CSV reports.

## Usage
```bash
python3 -m venv venv && source venv/bin/activate
pip install -r requirements.txt

python scripts/ingest_csv.py
python scripts/dedupe.py
python scripts/simple_metrics.py

Outputs appear in out/reports/.

Notes

Sample data are synthetic.

SQL models mirror what later became production Postgres views.

This was my learning step before moving to Airflow-based pipelines in 2020.

