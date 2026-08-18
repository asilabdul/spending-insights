import pandas as pd

def large_charges(frame: pd.DataFrame, threshold: float = 200) -> pd.DataFrame:
    return frame[frame['amount'] >= threshold].sort_values('amount', ascending=False)
