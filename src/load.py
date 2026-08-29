from pathlib import Path
import pandas as pd
from src.vendors import canonical_vendor
from src.clean import drop_duplicates

def load_csv(path: str | Path) -> pd.DataFrame:
    frame = pd.read_csv(path)
    frame['date'] = pd.to_datetime(frame['date'], format='mixed')
    frame['amount'] = pd.to_numeric(frame['amount'], errors='coerce').fillna(0)
    frame['vendor'] = frame['vendor'].map(canonical_vendor)
    frame['currency'] = 'USD'
    return drop_duplicates(frame.sort_values('date'))

def load_dir(folder: str | Path) -> pd.DataFrame:
    files = sorted(Path(folder).glob('*.csv'))
    if not files:
        raise FileNotFoundError(f'no csv files in {folder}')
    return pd.concat([load_csv(f) for f in files], ignore_index=True)
