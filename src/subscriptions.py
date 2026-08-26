import pandas as pd
from src.summarize import with_category

def recurring(frame: pd.DataFrame) -> pd.DataFrame:
    tagged = with_category(frame)
    counts = tagged.groupby('vendor').size().rename('times')
    amounts = tagged.groupby('vendor')['amount'].median().rename('typical')
    merged = pd.concat([counts, amounts], axis=1)
    return merged[merged['times'] >= 2].sort_values('times', ascending=False)
