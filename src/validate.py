REQUIRED = {'date', 'vendor', 'amount'}

def validate_columns(frame):
    missing = REQUIRED - set(frame.columns)
    if missing:
        raise ValueError(f'missing columns: {sorted(missing)}')
