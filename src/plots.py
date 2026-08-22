from pathlib import Path
import matplotlib.pyplot as plt
from src.summarize import monthly, with_category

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

def save_category_pie(frame, dest: str | Path):
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    totals = with_category(frame).groupby('category')['amount'].sum()
    ax = totals.plot(kind='pie', autopct='%1.0f%%', figsize=(7, 7))
    ax.set_ylabel('')
    ax.set_title('Share by category')
    fig = ax.get_figure()
    fig.tight_layout()
    fig.savefig(dest)
    plt.close(fig)
    return dest
