import pandas as pd
from src.summarize import with_category

DEFAULT_BUDGET = {
    'housing': 1850,
    'groceries': 280,
    'dining': 120,
    'transit': 80,
    'subscription': 40,
    'utilities': 90,
}

def vs_budget(frame: pd.DataFrame, month: str) -> pd.DataFrame:
    tagged = with_category(frame)
    tagged['month'] = tagged['date'].dt.to_period('M').astype(str)
    actual = tagged[tagged['month'] == month].groupby('category')['amount'].sum()
    rows = []
    for cat, planned in DEFAULT_BUDGET.items():
        spent = float(actual.get(cat, 0))
        rows.append({'category': cat, 'budget': planned, 'actual': spent, 'delta': planned - spent})
    return pd.DataFrame(rows)
