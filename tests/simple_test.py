# tests/simple_test.py
def test_add():
    assert 1 + 1 == 2



# ADDED FOR WEEK 3 activity
def test_subtract_fail():
    # This test will fail intentionally
    assert 5 - 3 == 3  # Should be 2, not 3!