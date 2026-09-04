# Spending Insights

Turn bank CSVs into monthly pictures of where the money went.

## Setup

```bash
pip install -r requirements.txt
pytest
python -m src.cli --month 2026-05
```

Outputs land in `output/`: stacked bars, a category pie, and a markdown budget report.

Sample data in `data/` is fictional spring 2026 spending.
