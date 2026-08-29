import pandas as pd

def drop_duplicates(frame: pd.DataFrame) -> pd.DataFrame:
    return frame.drop_duplicates(subset=['date', 'vendor', 'amount'], keep='first')
