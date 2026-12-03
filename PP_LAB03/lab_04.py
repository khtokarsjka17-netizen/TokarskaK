import re


def clean_price(text, kind):
    if kind not in ("uah", "range"):
        raise ValueError(f"Невідомий тип ціни: {kind}")

    if text is None:
        return None if kind == "uah" else {"min": None, "max": None}

    original_text = text
    text = text.lower()
    text = " ".join(text.split())

    if not re.search(r"\d", text):
        return None if kind == "uah" else {"min": None, "max": None}

    if kind == "uah":
        cleaned = re.sub(r"\b(від|грн|uah)\b", "", text)
        cleaned = cleaned.replace("₴", "")
        cleaned = re.sub(r"\s+", "", cleaned)
        cleaned = cleaned.replace(",", ".")

        if not re.fullmatch(r"\d+(?:\.\d{1,2})?", cleaned):
            raise ValueError(f"Некоректна ціна: {original_text}")

        return float(cleaned)

    text = re.sub(r"\bгрн\b", "", text)
    text = " ".join(text.split())

    number = r"\d+(?: \d{3})*"

    match = re.fullmatch(
        rf"від ({number}) до ({number})|від ({number})|до ({number})|({number})",
        text
    )

    if not match:
        raise ValueError(f"Некоректна ціна: {original_text}")

    if match.group(1):
        minimum = int(match.group(1).replace(" ", ""))
        maximum = int(match.group(2).replace(" ", ""))
    elif match.group(3):
        minimum = int(match.group(3).replace(" ", ""))
        maximum = None
    elif match.group(4):
        minimum = None
        maximum = int(match.group(4).replace(" ", ""))
    else:
        minimum = int(match.group(5).replace(" ", ""))
        maximum = minimum

    if minimum is not None and maximum is not None and minimum > maximum:
        raise ValueError(f"Некоректний діапазон: {original_text}")

    return {"min": minimum, "max": maximum}