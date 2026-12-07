"""Run with python -m unittest discover -v."""
import unittest
from decimal import Decimal
from converter import feet_to_meters
from agent import ConversionAgent

class TestAgent(unittest.TestCase):
    def test_exact_conversion(self):
        self.assertEqual(feet_to_meters(Decimal("10")), Decimal("3.0480"))
    def test_natural_language(self):
        self.assertIn("3.048 meters", ConversionAgent().run("convert 10 feet to meters"))
    def test_negative(self):
        self.assertIn("-0.6096 meters", ConversionAgent().run("-2 ft"))
    def test_missing_value(self):
        self.assertIn("numeric", ConversionAgent().run("convert feet to meters"))
    def test_wrong_direction(self):
        self.assertIn("only", ConversionAgent().run("convert 5 meters to feet"))

if __name__ == "__main__":
    unittest.main()
