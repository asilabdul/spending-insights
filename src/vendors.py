ALIASES = {
    "trader joe's": 'Trader Joe\'s',
    'trader joes': 'Trader Joe\'s',
    'nyct': 'NYCT',
}

def canonical_vendor(name: str) -> str:
    key = name.strip().lower()
    return ALIASES.get(key, name.strip())
