def summarize_response(raw: str) -> str:
    """Розбирає HTTP-відповідь і повертає короткий звіт."""

    if not isinstance(raw, str) or not raw.strip():
        raise ValueError("Порожня відповідь")

    separator = "\r\n\r\n"

    if separator in raw:
        headers_part, body = raw.split(separator, 1)
    else:
        headers_part = raw
        body = ""

    lines = headers_part.split("\r\n")

   
    status_line = lines[0]
    parts = status_line.split(None, 2)

    if (
        len(parts) < 2
        or not parts[0].startswith("HTTP/")
        or len(parts[1]) != 3
        or not all(ord(c)< 128 for c in parts[1])
        or not parts[1].isdigit()
        or not 100 <= int(parts[1]) <= 599
    ):
        raise ValueError("Некоректний рядок стану")

    code = parts[1]
    reason = parts[2] if len(parts) == 3 else ""


    headers = {}

    for line in lines[1:]:
        if not line:
            continue

        if ":" not in line:
            raise ValueError(f"Некоректний заголовок: {line}")

        name, value = line.split(":", 1)
        name = name.strip()
        value = value.strip()

        if not name:
            raise ValueError(f"Некоректний заголовок: {line}")

        name = name.lower()

        if name in headers:
            headers[name] += ", " + value
        else:
            headers[name] = value

   
    content_length = headers.get("content-length")

    if content_length is not None:
       if not all(ord(c) < 128 for c in content_length) or not content_length.isdigit():
            raise ValueError("Некоректний Content-Length")

 
    status_classes = {
        "1": "інформаційна",
        "2": "успіх",
        "3": "перенаправлення",
        "4": "помилка клієнта",
        "5": "помилка сервера",
    }

    status_class = status_classes[code[0]]

  
    content_type = headers.get("content-type", "")
    content_type = content_type.split(";", 1)[0].strip().lower()

    if not content_type:
        content_type = "немає"

  
    body_length = len(body.encode("utf-8"))

 
    if content_length is None:
        length_status = "не вказано"
    elif int(content_length) == body_length:
        length_status = "збігається"
    else:
        length_status = "не збігається"


    status_text = f"Статус: {code}"

    if reason:
        status_text += f" {reason}"

    status_text += f" ({status_class})"

    return "\n".join([
        status_text,
        f"Тип: {content_type}",
        f"Довжина тіла: {body_length} байт",
        f"Content-Length: {length_status}",
    ])