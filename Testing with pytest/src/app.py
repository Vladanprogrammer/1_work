"""Figure model used to demonstrate pytest testing."""

from math import isfinite


class Figure:
    FIGURES = ("square", "rectangle", "triangle")

    _ANGLES = {
        "square": (90, 90, 90, 90),
        "rectangle": (90, 90, 90, 90),
        "triangle": (60, 60, 60),
    }

    def __init__(self, figure_type: str, length: int | float) -> None:
        if not isinstance(figure_type, str) or figure_type not in self.FIGURES:
            raise ValueError(f"Unknown figure type: {figure_type!r}.")

        assert (
            isinstance(length, (int, float))
            and not isinstance(length, bool)
            and isfinite(length)
            and length > 0
        ), "Length must be a finite positive number."

        self.type = figure_type
        self._length = length

    @property
    def get_figure_length(self) -> int | float:
        return self._length

    def get_angles(self) -> tuple[int, ...]:
        return self._ANGLES[self.type]
