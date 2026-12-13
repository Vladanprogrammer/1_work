import pytest

from src.app import Figure


@pytest.fixture
def square_length_ten() -> Figure:
    """Provide a square with side length 10 to each requesting test."""
    return Figure("square", 10)


@pytest.fixture(scope="module")
def allowed_figures() -> tuple[str, ...]:
    """Provide the immutable list of supported figures for this module."""
    return Figure.FIGURES
