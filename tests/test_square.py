import pytest
import source.shapes as shapes

#to test multiple values, instead of using for loops
@pytest.mark.parametrize("side, expected",[(2,4),(4,16), (3,9), (9,81)])
def test_multiple_side(side, expected):
    assert shapes.Square(side).area() == expected


@pytest.mark.parametrize("side, expected",[(2,8),(4,16), (3,12), (9,36)])
def test_perimeter(side, expected):
    assert shapes.Square(side).perimeter() == expected
