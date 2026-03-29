import unittest
import source.unit_calc as calc

class TestCalc(unittest.TestCase):

    def test_add(self):
        self.assertEqual(calc.add(1,2),3)
        self.assertEqual(calc.add(1,-2),-1)
        self.assertEqual(calc.add(10,3),13)

    def test_sub(self):
        self.assertEqual(calc.subtract(1, 2), -1)
        self.assertEqual(calc.subtract(1, -2), 3)
        self.assertEqual(calc.subtract(10, 3), 7)

    def test_multiply(self):
        self.assertEqual(calc.multiply(1,2), 2)
        self.assertEqual(calc.multiply(1,-2), -2)
        self.assertEqual(calc.multiply(10,3), 30)

    def test_divide(self):
        self.assertEqual(calc.divide(1,2), 0)
        self.assertEqual(calc.divide(1,-2), -1)
        #self.assertRaises(ValueError,calc.divide,1,0)
        with self.assertRaises(ValueError):  #using context managaer
            calc.divide(10,0)



