import pytest

from src.app import Figure


@pytest.mark.unit
def test_triangle_type():
    triangle = Figure("triangle", 4)
    assert triangle.type == "triangle"


@pytest.mark.unit
def test_square_length_fixture(square_length_ten):
    assert square_length_ten.type == "square"
    assert square_length_ten.get_figure_length == 10


@pytest.mark.parametrize("figure_type", Figure.FIGURES, ids=["square", "rectangle", "triangle"])
def test_allowed_figure_types(figure_type):
    figure = Figure(figure_type, 1)
    assert figure.type == figure_type


@pytest.mark.parametrize(
    ("figure_type", "expected_angles"),
    [
        ("square", (90, 90, 90, 90)),
        ("rectangle", (90, 90, 90, 90)),
        ("triangle", (60, 60, 60)),
    ],
    ids=["square", "rectangle", "triangle"],
)
def test_figure_angles(figure_type, expected_angles):
    assert Figure(figure_type, 3).get_angles() == expected_angles


@pytest.mark.parametrize(
    "figure_type",
    ["", "circle", "pentagon", None],
    ids=["empty", "circle", "pentagon", "not-a-string"],
)
def test_invalid_figure_type(figure_type):
    with pytest.raises(ValueError, match="Unknown figure type"):
        Figure(figure_type, 1)


@pytest.mark.parametrize(
    "length",
    [0, -1, 0.0, "10", None, True, float("inf"), float("nan")],
    ids=["zero", "negative", "zero-float", "string", "none", "boolean", "infinity", "nan"],
)
def test_invalid_figure_length(length):
    with pytest.raises(AssertionError, match="Length must be"):
        Figure("square", length)


def test_module_fixture_contains_allowed_figures(allowed_figures):
    assert allowed_figures == ("square", "rectangle", "triangle")


def test_module_fixture_values_are_accepted(allowed_figures):
    assert all(Figure(figure_type, 1).type == figure_type for figure_type in allowed_figures)
