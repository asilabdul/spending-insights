from pathlib import Path
import pandas as pd

def load_csv(path: str | Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    frame['date'] = pd.to_datetime(frame['date'])
    frame['amount'] = pd.to_numeric(frame['amount'])
    return frame

def load_dir(folder: str | Path) -> pd.DataFrame:
    files = sorted(Path(folder).glob('*.csv'))
    return pd.concat([load_csv(f) for f in files], ignore_index=True)
