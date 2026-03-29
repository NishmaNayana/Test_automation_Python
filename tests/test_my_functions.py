import pytest
import source.main_functions as my_functions
import time

def test_add():
    result=my_functions.add(1,3)
    assert result == 4


def test_divide():
    result=my_functions.divide(3,1)
    assert result == 3


def test_zero_division():
    with pytest.raises(ValueError):
        my_functions.divide(3,0)


#slow tag
@pytest.mark.slow
def test_very_slow():
    time.sleep(5)
    result = my_functions.divide(3, 1)
    assert result == 3

@pytest.mark.skip(reason="This feature is currently broken")
def test_add():
    assert my_functions.add(1,3) == 4


#when you know some tests will fail and dont want to fix it
@pytest.mark.xfail(reason="No we cannot divide by zero")
def test_divide_zero_broken():
    my_functions.divide(3,0)
