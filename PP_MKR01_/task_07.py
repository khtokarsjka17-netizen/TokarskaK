from typing import Callable


def make_counter(step: int) -> Callable:
    count = 0

    def counter():
        nonlocal count
        count += step
        return count

    return counter


def apply_n(f, n: int) -> list:
    return [f() for _ in range(n)] if n > 0 else []