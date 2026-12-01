def solve(n: str) -> str:
    error = "Помилка: n має бути цілим від 1 до 12"
    s = n.strip()
    if not (s.isdigit() and all(c in '0123456789' for c in s)):
        return error
    value = int(s)
    if not 1 <= value <= 12:
        return error
    products = [value * k for k in range(1, 11)]
    lines = [f"{value} x {k} = {p}" for k, p in zip(range(1, 11), products)]
    lines.append(f"Сума: {sum(products)}")
    return "\n".join(lines)