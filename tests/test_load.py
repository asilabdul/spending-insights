from src.load import load_dir

def test_loads_sample():
    frame = load_dir('data')
    assert len(frame) > 10
    assert 'amount' in frame.columns
