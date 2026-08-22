# Spending Insights

Turn bank CSVs into monthly pictures of where the money went.

```bash
pip install -r requirements.txt
python -c "from src.load import load_dir; print(load_dir('data').head())"
```

Drop one CSV per month in `data/` with columns `date,vendor,amount,note`.
