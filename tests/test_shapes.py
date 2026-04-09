import unittest
import math 
from shapecalc.shapes import Circle

class TestCircle(unittest.TestCase):
    def test_circle_area(self):
        c=Circle(2)
        self.assertAlmostEqual(c.area(),math.pi * 4,places=6)

    def test_circle_invalid_raise(self):
        with self.assertRaises(ValueError):
            Circle(0)

if __name__=="__main__":
    unittest.main()
    #this is new'