from pathlib import Path
from src.summarize import monthly, with_category
from src.budget import vs_budget

def write_report(frame, month: str, dest: str | Path):
    dest = Path(dest)
    dest.parent.mkdir(parents=True, exist_ok=True)
    tagged = with_category(frame)
    total = tagged[tagged['date'].dt.to_period('M').astype(str) == month]['amount'].sum()
    lines = [f'# Spending {month}', '', f'Total spent: ${total:.2f}', '', '## vs budget', '']
    table = vs_budget(frame, month)
    lines.append(table.to_markdown(index=False))
    dest.write_text('\n'.join(lines) + '\n', encoding='utf-8')
    return dest
