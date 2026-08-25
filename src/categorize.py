RULES = {
    'groceries': ['trader joe', 'whole foods', 'aldi', 'key food'],
    'transit': ['metrocard', 'nyct', 'uber', 'lyft'],
    'subscription': ['spotify', 'netflix', 'icloud', 'youtube'],
    'housing': ['rent'],
    'utilities': ['con edison', 'verizon'],
    'dining': ['sweetgreen', 'chipotle', 'restaurant'],
    'coffee': ['blue bottle', 'starbucks'],
    'travel': ['airbnb', 'flight', 'delta', 'jetblue'],
    'household': ['amazon', 'target', 'ikea'],
}

def categorize(vendor: str, note: str = '') -> str:
    blob = f'{vendor} {note}'.lower()
    if 'farmer' in blob or 'produce' in blob:
        return 'groceries'
    for label, needles in RULES.items():
        if any(n in blob for n in needles):
            return label
    return 'other'
