from pathlib import Path
import matplotlib.pyplot as plt
from src.summarize import monthly

def save_monthly_bars(frame, dest: str | Path):
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    pivot = monthly(frame).pivot(index='month', columns='category', values='amount').fillna(0)
    ax = pivot.plot(kind='bar', stacked=True, figsize=(10, 5))
    ax.set_ylabel('USD')
    ax.set_title('Spending by month')
    fig = ax.get_figure()
    fig.tight_layout()
    fig.savefig(dest)
    plt.close(fig)
    return dest
