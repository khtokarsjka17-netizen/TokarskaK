"""МКР PP. Завдання 09: Агрегатор журналу з файлу."""

import re
from typing import Dict, List, Tuple

_LEVELS = ("INFO", "WARN", "ERROR")
_DIGITS_RE = re.compile(r"[0-9]+")


def summarize_log(path: str) -> Tuple[Dict[str, dict], List[str]]:
    """Підсумовує час відповідей сервісів із файлу журналу."""
    times = {}
    errors = []

    with open(path, encoding="utf-8") as file:
        number = 0
        for raw_line in file:
            line = raw_line.strip()
            if not line:
                continue
            number += 1

            fields = [part.strip() for part in line.split(";")]
            if len(fields) != 3:
                errors.append("Рядок {}: очікується 3 поля".format(number))
                continue

            level, service, ms_text = fields
            if level not in _LEVELS:
                errors.append("Рядок {}: некоректний рівень".format(number))
                continue
            if not service:
                errors.append("Рядок {}: порожній сервіс".format(number))
                continue
            if not _DIGITS_RE.fullmatch(ms_text):
                errors.append("Рядок {}: некоректний час".format(number))
                continue

            times.setdefault(service, []).append(int(ms_text))

    summary = {}
    for service, values in times.items():
        summary[service] = {
            "count": len(values),
            "avg_ms": round(sum(values) / len(values), 2),
            "max_ms": max(values),
        }

    return summary, errors