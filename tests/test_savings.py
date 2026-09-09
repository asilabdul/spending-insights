from src.savings import savings_rate

def test_rate():
    assert abs(savings_rate(4000, 3000) - 0.25) < 1e-9
