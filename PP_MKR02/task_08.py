import re
from typing import List, Tuple

_NUMBER_RE = re.compile(r"-?[0-9]+(\.[0-9]+)?")


class ParseError(Exception):
    """Помилка розбору числа."""


def parse_one(text: str) -> float:
    """Розбирає один рядок у число або піднімає ParseError."""
    if not isinstance(text, str) or not _NUMBER_RE.fullmatch(text.strip()):
        raise ParseError("Некоректне число: {}".format(text))
    return float(text.strip())


def parse_numbers(items: List[str]) -> Tuple[List[float], List[str]]:
    """Повертає пару (числа, помилки)."""
    numbers = []
    errors = []
    for i, item in enumerate(items, start=1):
        try:
            numbers.append(parse_one(item))
        except ParseError as exc:
            errors.append("Елемент {}: {}".format(i, exc))
    return numbers, errors