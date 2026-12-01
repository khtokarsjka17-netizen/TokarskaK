def solve(password: str) -> str:
    missing = []
    if len(password) < 8:
        missing.append("довжини")
    if not any(c.isdigit() for c in password):
        missing.append("цифри")
    if not any(c.isupper() for c in password):
        missing.append("великої літери")
    if not any(c.islower() for c in password):
        missing.append("малої літери")
    if not missing:
        return "Пароль прийнято"
    return "Не вистачає: " + ", ".join(missing)