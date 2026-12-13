"""Intentionally defective model for the pytest failure demonstration."""


class Figure:
    def __init__(self, figure_type: str, length: int) -> None:
        self.type = figure_type
        self._length = length

    @property
    def get_figure_length(self) -> int:
        # Intentional defect: return a length that is one unit too large.
        return self._length + 1
