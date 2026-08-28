import argparse
from src.load import load_dir
from src.plots import save_monthly_bars, save_category_pie
from src.report import write_report

def main(argv=None):
    parser = argparse.ArgumentParser(prog='spending')
    parser.add_argument('--data', default='data')
    parser.add_argument('--month', default='2026-05')
    args = parser.parse_args(argv)
    frame = load_dir(args.data)
    save_monthly_bars(frame, 'output/monthly.png')
    save_category_pie(frame, 'output/share.png')
    write_report(frame, args.month, f'output/{args.month}.md')
    print('wrote output/ charts and report')

if __name__ == '__main__':
    main()
