# Spending Insights

A Python CLI tool that cleans, categorizes, and visualizes bank statement CSVs into monthly spending breakdowns, heatmaps, recurring subscription summaries, and outlier reports.

![Monthly Spending Chart Sample](docs/screenshot-placeholder.png)
<!-- Replace with a generated matplotlib chart/heatmap PNG from the sample data -->

## Features
- Config-driven merchant categorization and budget thresholds (`config.yaml`)
- Automated data cleaning, validation, recurring subscription detection, and outlier flagging
- Monthly visual reports and spending heatmaps via `matplotlib`
- Ships with synthetic sample monthly CSVs (`data/2026-04.csv` – `2026-06.csv`) and `pytest` unit tests

## Tech Stack
- **Language & Libraries:** Python, pandas, matplotlib, PyYAML, Jupyter
- **Testing & Tooling:** pytest, Makefile, pyproject.toml

## Run Locally
```bash
pip install -r requirements.txt
pytest
python -m src.cli --month 2026-06
```

## What I Built & Learned
- Designed a modular ETL-style pipeline (`load` → `clean` → `validate` → `categorize` → `summarize` → `plots` / `report`) separated cleanly by responsibility.
- Used synthetic datasets and `pytest` assertions to verify categorization rules, savings math, and outlier detection reproducibly.
