"""Приклади правильного й неправильного введення."""

from app import validate_positive_integer


def main() -> None:
    for raw_value in ("12", "abc"):
        try:
            result = validate_positive_integer(raw_value)
        except ValueError as error:
            print(f"Введення {raw_value!r}: помилка — {error}")
        else:
            print(f"Введення {raw_value!r}: прийнято число {result}")


if __name__ == "__main__":
    main()
