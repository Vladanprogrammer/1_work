import unittest

from figure_bug import Figure


class TestFigureLengthBeforeFix(unittest.TestCase):
    def test_figure_length_is_the_value_used_at_creation(self):
        self.assertEqual(5, Figure("квадрат", 5).get_figure_length)


if __name__ == "__main__":
    unittest.main()
