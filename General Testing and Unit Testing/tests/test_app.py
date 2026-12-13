import unittest
from unittest.mock import patch

from src.app import (
    Figure,
    assert_positive_number,
    count_vowels,
    input_positive_integer,
    validate_positive_integer,
)


class TestNumberValidation(unittest.TestCase):
    def test_positive_integer_and_invalid_inputs(self):
        for raw_value, expected in (("12", 12), (" 5 ", 5), ("+3", 3)):
            with self.subTest(raw_value=raw_value):
                self.assertEqual(expected, validate_positive_integer(raw_value))

        for raw_value in ("", "текст", "0", "-2", "2.5"):
            with self.subTest(raw_value=raw_value):
                with self.assertRaises(ValueError):
                    validate_positive_integer(raw_value)

    def test_assert_positive_number_rejects_non_positive_value(self):
        assert_positive_number(1)
        with self.assertRaises(AssertionError):
            assert_positive_number(0)

    @patch("builtins.input", return_value="7")
    def test_input_positive_integer_uses_mock(self, mock_input):
        self.assertEqual(7, input_positive_integer())
        mock_input.assert_called_once_with("Введіть додатне ціле число: ")


class TestCountVowels(unittest.TestCase):
    def test_count_vowels_in_latin_text(self):
        self.assertEqual(6, count_vowels("Automation"))

    def test_count_vowels_in_ukrainian_text(self):
        self.assertEqual(4, count_vowels("Привіт, світе!"))

    def test_empty_text_and_digits_have_no_vowels(self):
        for text in ("", "123 456 !?"):
            with self.subTest(text=text):
                self.assertEqual(0, count_vowels(text))


class TestFigure(unittest.TestCase):
    def test_type_and_length_for_each_figure(self):
        for figure_type in ("квадрат", "прямокутник", "трикутник"):
            with self.subTest(figure_type=figure_type):
                figure = Figure(figure_type, 5)
                self.assertEqual(figure_type, figure.get_figure_type)
                self.assertEqual(5, figure.get_figure_length)

    def test_angles_for_each_figure(self):
        expected_angles = {
            "квадрат": (90, 90, 90, 90),
            "прямокутник": (90, 90, 90, 90),
            "трикутник": (60, 60, 60),
        }
        for figure_type, angles in expected_angles.items():
            with self.subTest(figure_type=figure_type):
                self.assertEqual(angles, Figure(figure_type, 2).get_angles())

    def test_unknown_type_and_invalid_length_are_rejected(self):
        for figure_type in ("коло", ""):
            with self.subTest(figure_type=figure_type):
                with self.assertRaises(ValueError):
                    Figure(figure_type, 1)

        for length in (0, -1, float("inf"), float("nan"), True):
            with self.subTest(length=length):
                with self.assertRaises(ValueError):
                    Figure("квадрат", length)


if __name__ == "__main__":
    unittest.main()
