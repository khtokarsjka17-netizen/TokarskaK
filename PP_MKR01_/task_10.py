from collections import deque
from typing import List, Optional, Tuple


def windows(items, k: int):
    if k <= 0:
        raise ValueError("k має бути додатним")
    buf = deque(maxlen=k)
    for item in items:
        buf.append(item)
        if len(buf) == k:
            yield tuple(buf)


def run_lengths(items):
    marker = object()
    current = marker
    length = 0
    for item in items:
        if current is not marker and item == current:
            length += 1
        else:
            if current is not marker:
                yield (current, length)
            current = item
            length = 1
    if current is not marker:
        yield (current, length)


def best_window(values: List[int], k: int) -> Optional[Tuple[int, int]]:
    best = None
    for start, w in enumerate(windows(values, k)):
        s = sum(w)
        if best is None or s > best[1]:
            best = (start, s)
    return best