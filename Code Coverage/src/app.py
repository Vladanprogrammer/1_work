"""Small figure model used to demonstrate line and branch coverage."""


class Figure:
    FIGURES = ("square", "rectangle", "triangle")

    def __init__(self, figure_type: str, length: int | float) -> None:
        if figure_type not in self.FIGURES:
            raise ValueError(f"Unknown figure type: {figure_type!r}.")
        if (
            isinstance(length, bool)
            or not isinstance(length, (int, float))
            or length <= 0
        ):
            raise ValueError("Length must be a positive number.")

        self.type = figure_type
        self._length = length

    @property
    def get_figure_length(self) -> int | float:
        return self._length

    def get_angles(self) -> tuple[int, ...]:
        if self.type == "square":
            return (90, 90, 90, 90)
        if self.type == "rectangle":
            return (90, 90, 90, 90)
        return (60, 60, 60)


def main() -> None:
    triangle = Figure("triangle", 4)
    print(triangle.get_angles())


if __name__ == "__main__":  # pragma: no cover
    main()
