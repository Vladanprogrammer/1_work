import pytest

from src.app import Figure


@pytest.mark.parametrize("figure_type", Figure.FIGURES)
def test_allowed_figure_type(figure_type):
    assert Figure(figure_type, 1).type == figure_type


def test_figure_length_property():
    assert Figure("square", 10).get_figure_length == 10


@pytest.mark.parametrize(
    ("figure_type", "expected_angles"),
    [
        ("square", (90, 90, 90, 90)),
        ("rectangle", (90, 90, 90, 90)),
        ("triangle", (60, 60, 60)),
    ],
)
def test_figure_angles(figure_type, expected_angles):
    assert Figure(figure_type, 4).get_angles() == expected_angles


@pytest.mark.parametrize("figure_type", ["circle", "", None])
def test_invalid_figure_type(figure_type):
    with pytest.raises(ValueError, match="Unknown figure type"):
        Figure(figure_type, 1)


@pytest.mark.parametrize("length", [0, -1, "4", None, True])
def test_invalid_length(length):
    with pytest.raises(ValueError, match="Length must be"):
        Figure("square", length)


def test_triangle_angles_without_assertion():
    """Weak test used only to show that line coverage cannot prove correctness."""
    Figure("triangle", 4).get_angles()


def test_main_prints_triangle_angles(capsys):
    from src.app import main

    main()
    assert capsys.readouterr().out.strip() == "(60, 60, 60)"
