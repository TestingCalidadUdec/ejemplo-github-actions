from facto import factorial
import pytest

def test_factorial_with_positive_number():
    assert factorial(3) == 6
    assert factorial(4) == 24
    assert factorial(5) == 120

def test_factorial_with_zero():
    assert factorial(0) == 1

def test_factorial_with_one():
    assert factorial(1) == 1

def test_factorial_with_negative_number():
    with pytest.raises(ValueError):
        factorial(-1)
