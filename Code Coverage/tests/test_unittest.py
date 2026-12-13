import unittest

from src.app import Figure


class TestFigureWithUnittest(unittest.TestCase):
    def test_triangle_angles(self):
        self.assertEqual((60, 60, 60), Figure("triangle", 4).get_angles())

    def test_square_angles(self):
        self.assertEqual((90, 90, 90, 90), Figure("square", 2).get_angles())


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
