"""Невеликий приклад функцій і класу для вправ із тестування."""

from math import isfinite


def assert_positive_number(number: float) -> None:
    """Перевіряє додатність числа твердженням assert."""
    assert number > 0, "Число має бути більшим за нуль!"


def validate_positive_integer(raw_value: str) -> int:
    """Перетворює введення на додатне ціле число або викликає ValueError."""
    try:
        value = int(raw_value.strip(), 10)
    except (AttributeError, ValueError) as error:
        raise ValueError("Введіть ціле число.") from error

    if value <= 0:
        raise ValueError("Число має бути більшим за нуль.")
    return value


def input_positive_integer() -> int:
    """Читає рядок через input() і перевіряє його."""
    return validate_positive_integer(input("Введіть додатне ціле число: "))


def count_vowels(text: str) -> int:
    """Рахує голосні літери в українському та латинському тексті."""
    vowels = frozenset("аеєиіїоуюяaeiou")
    return sum(character.casefold() in vowels for character in text)


class Figure:
    """Тип фігури, довжина її сторони та внутрішні кути."""

    _ANGLES = {
        "квадрат": (90, 90, 90, 90),
        "прямокутник": (90, 90, 90, 90),
        "трикутник": (60, 60, 60),
    }

    def __init__(self, figure_type: str, length: int | float) -> None:
        normalized_type = figure_type.casefold() if isinstance(figure_type, str) else ""
        if normalized_type not in self._ANGLES:
            raise ValueError(f"Невідомий тип фігури: {figure_type!r}.")

        if (
            isinstance(length, bool)
            or not isinstance(length, (int, float))
            or not isfinite(length)
            or length <= 0
        ):
            raise ValueError("Довжина має бути скінченним додатним числом.")

        self._figure_type = normalized_type
        self._length = length

    @property
    def get_figure_type(self) -> str:
        return self._figure_type

    @property
    def get_figure_length(self) -> int | float:
        return self._length

    def get_angles(self) -> tuple[int, ...]:
        return self._ANGLES[self._figure_type]
