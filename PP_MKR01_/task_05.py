def solve(text: str) -> str:
    freq = {}
    for ch in text.lower():
        if ch.isspace():
            continue
        freq[ch] = freq.get(ch, 0) + 1
    if not freq:
        return "Порожній текст"
    top = sorted(freq.items(), key=lambda kv: (-kv[1], kv[0]))[:5]
    lines = [f"{ch}: {cnt}" for ch, cnt in top]
    lines.append(f"Різних символів: {len(freq)}")
    return "\n".join(lines)