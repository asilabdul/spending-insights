import argparse
from src.load import load_dir
from src.plots import save_monthly_bars, save_category_pie
from src.report import write_report
from src.config import load_config

def main(argv=None):
    cfg = load_config()
    parser = argparse.ArgumentParser(prog='spending', description='Build charts and a monthly report')
    parser.add_argument('--data', default=cfg.get('data_dir', 'data'))
    parser.add_argument('--month', default=cfg.get('default_month', '2026-05'))
    args = parser.parse_args(argv)
    frame = load_dir(args.data)
    save_monthly_bars(frame, 'output/monthly.png')
    save_category_pie(frame, 'output/share.png')
    write_report(frame, args.month, f'output/{args.month}.md')
    print(f'wrote output/ for {args.month}')

if __name__ == '__main__':
    main()
