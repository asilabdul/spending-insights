RULES = {
    'groceries': ['trader joe', 'whole foods', 'aldi'],
    'transit': ['metrocard', 'nyct', 'uber'],
    'subscription': ['spotify', 'netflix', 'icloud'],
    'housing': ['rent'],
    'utilities': ['con edison', 'verizon'],
    'dining': ['sweetgreen', 'chipotle'],
    'coffee': ['blue bottle', 'starbucks'],
    'travel': ['airbnb', 'flight', 'delta'],
}

def categorize(vendor: str, note: str = '') -> str:
    blob = f'{vendor} {note}'.lower()
    for label, needles in RULES.items():
        if any(n in blob for n in needles):
            return label
    return 'other'
