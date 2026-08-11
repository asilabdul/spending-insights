from pathlib import Path
import pandas as pd

def load_csv(path: str | Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    frame['date'] = pd.to_datetime(frame['date'], format='mixed')
    frame['amount'] = pd.to_numeric(frame['amount'], errors='coerce').fillna(0)
    frame['vendor'] = frame['vendor'].str.strip()
    return frame.sort_values('date')

def load_dir(folder: str | Path) -> pd.DataFrame:
    files = sorted(Path(folder).glob('*.csv'))
    if not files:
        raise FileNotFoundError(f'no csv files in {folder}')
    return pd.concat([load_csv(f) for f in files], ignore_index=True)
