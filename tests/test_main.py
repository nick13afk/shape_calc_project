import unittest
import math
from unittest.mock import patch

from main import get_number, run_once
class TestMainInput(unittest.TestCase):
    @patch("builtins.input", return_value="5")
    def test_get_number_returns_float(self, mock_input):
        result = get_number("Enter a number: ")
        self.assertEqual(result, 5.0)
        mock_input.assert_called()

class TestMainFlow(unittest.TestCase):
    @patch("builtins.input", side_effect=["circle", "2"])
    def test_run_once_circle(self, mock_input):
        result = run_once()
        expected = math.pi * (2 ** 2)
        self.assertAlmostEqual(result, expected, places=6)

    @patch("builtins.input", side_effect=["rectangle", "4", "3"])
    def test_run_once_rectangle(self, mock_input):
        result = run_once()
        self.assertEqual(result, 12)

    @patch("builtins.input", side_effect=["rectangle", "4", "3"])
    def test_run_once_rectangle(self, mock_input):
        result = run_once()
        self.assertEqual(result, 12)

    @patch("builtins.input", side_effect=["banana"])
    def test_run_once_invalid_choice_returns_none(self, mock_input):
        result = run_once()
        self.assertIsNone(result)

    @patch("builtins.input", side_effect=["circle", "-1"])
    def test_run_once_circle_invalid_radius_raises(self, mock_input):
        with self.assertRaises(ValueError):
            run_once()
            #this is new
            
            
