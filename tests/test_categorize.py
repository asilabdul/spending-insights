from src.categorize import categorize

def test_groceries():
    assert categorize("Trader Joe's", 'weekly shop') == 'groceries'

def test_fallback():
    assert categorize('Mystery LLC') == 'other'
