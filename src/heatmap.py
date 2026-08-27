import pandas as pd

def weekday_spend(frame: pd.DataFrame) -> pd.DataFrame:
    tmp = frame.copy()
    tmp['weekday'] = tmp['date'].dt.day_name()
    return tmp.groupby('weekday', as_index=False)['amount'].sum()
