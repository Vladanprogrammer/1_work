"""Навмисно дефектна версія Figure лише для демонстрації тесту до виправлення."""


class Figure:
    def __init__(self, figure_type: str, length: int) -> None:
        self.figure_type = figure_type
        self._length = length

    @property
    def get_figure_length(self) -> int:
        # Навмисна помилка: до заданої довжини додається зайва одиниця.
        return self._length + 1
