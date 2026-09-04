import pandas as pd

def weekday_spend(frame: pd.DataFrame) -> pd.DataFrame:
    tmp = frame.copy()
    tmp['weekday'] = tmp['date'].dt.day_name()
    return tmp.groupby('weekday', as_index=False)['amount'].sum()

def weekend_share(frame: pd.DataFrame) -> float:
    tmp = frame.copy()
    weekend = tmp['date'].dt.dayofweek >= 5
    total = tmp['amount'].sum()
    if total == 0:
        return 0.0
    return float(tmp.loc[weekend, 'amount'].sum() / total)
