import pytest
import source.shapes as shapes
import math

class TestCircle:
    # to initialise variables before starting testing
    def setup_method(self,method):
        print(f"setting up {method}")
        self.circle=shapes.Circle(10)

    def teardown_method(self,method):
        print(f"finishing up {method}")

    def test_area(self):
        result=math.pi * self.circle.radius**2
        assert self.circle.area() == result
