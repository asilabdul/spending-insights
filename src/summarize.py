import pandas as pd
from src.categorize import categorize

def with_category(frame: pd.DataFrame) -> pd.DataFrame:
    out = frame.copy()
    notes = out['note'] if 'note' in out.columns else [''] * len(out)
    out['category'] = [categorize(v, n) for v, n in zip(out['vendor'], notes)]
    return out

def monthly(frame: pd.DataFrame) -> pd.DataFrame:
    tagged = with_category(frame)
    tagged['month'] = tagged['date'].dt.to_period('M').astype(str)
    return tagged.groupby(['month', 'category'], as_index=False)['amount'].sum()
