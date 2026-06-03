import sys
sys.path.append('../src')

from ndfl import calculate_ndfl

def test_basic_13_percent():
    # доход до 2.4 млн — ставка 13%
    assert calculate_ndfl(1_000_000) == 130_000.0

def test_second_bracket():
    # 312_000 + 0.15 * (3_000_000 - 2_400_000) = 402_000
    assert calculate_ndfl(3_000_000) == 312_000 + 0.15 * 600_000

def test_zero_income():
    assert calculate_ndfl(0) == 0
