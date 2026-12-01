from pathlib import Path


def parse_line(line):
    parts = [part.strip() for part in line.strip().split(";")]

    if len(parts) != 5:
        raise ValueError("Неправильна кількість полів")

    tracking_num, city, weight_text, price_text, status = parts

    if len(tracking_num) != 10 or not tracking_num.isdigit():
        raise ValueError("Некоректний трек-номер")

    try:
        weight = float(weight_text)
        price = float(price_text)
    except ValueError:
        raise ValueError("Вага або вартість не є додатними числами")

    if weight <= 0 or price <= 0:
        raise ValueError("Вага або вартість не є додатними числами")

    if status not in ("доставлено", "у дорозі"):
        raise ValueError("Невідомий статус")

    return {
        "tracking_num": tracking_num,
        "city": city,
        "weight": weight,
        "price": price,
        "status": status,
        "is_heavy": weight >= 10.0,
    }


def load_records(lines):
    records = []
    errors = []

    for number, line in enumerate(lines, start=1):
        try:
            records.append(parse_line(line))
        except ValueError as error:
            errors.append(f"Рядок {number}: {error}")

    return records, errors


def summarize(records):
    result = {}

    for record in records:
        city = record["city"]
        price = record["price"]

        if city not in result:
            result[city] = {
                "count": 0,
                "total": 0.0,
                "average": 0.0,
                "max": 0.0,
            }

        result[city]["count"] += 1
        result[city]["total"] += price
        result[city]["max"] = max(result[city]["max"], price)

    for city in result:
        result[city]["average"] = (
            result[city]["total"] / result[city]["count"]
        )

    return result


def unique_values(records):
    return sorted({record["city"] for record in records})


def top_n(records, n):
    if n <= 0:
        return []

    unique = {}

    for record in records:
        unique[record["tracking_num"]] = record

    return sorted(
        unique.values(),
        key=lambda r: (-r["price"], r["tracking_num"])
    )[:n]


def render_report(records):
    summary = summarize(records)

    lines = ["Звіт за містами:"]

    for city in sorted(summary):
        stats = summary[city]

        lines.append(
            f"Місто {city}: записів {stats['count']}, "
            f"сума {stats['total']:.2f}, "
            f"сер. вартість {stats['average']:.2f}, "
            f"макс. вартість {stats['max']:.2f}"
        )

    lines.append("Підсумковий рядок:")
    lines.append(f"Всього посилок: {len(records)}")

    return "\n".join(lines)


def handle_command(command, records):
    if command == "1":
        return render_report(records)

    if command == "2":
        cities = unique_values(records)
        return "\n".join(cities)

    if command == "3":
        top = top_n(records, 5)

        return "\n".join(
            f"{item['tracking_num']} - {item['price']:.2f}"
            for item in top
        )

    if command == "4":
        return "Вихід з програми"

    return "Невідома команда"


def main():
    data_file = (
        Path(__file__).resolve().parent.parent
        / "data"
        / "sample.txt"
    )

    try:
        with open(data_file, encoding="utf-8") as f:
            records, errors = load_records(f.readlines())
    except FileNotFoundError:
        print("Файл не знайдено")
        return

    for error in errors:
        print(error)

    while True:
        print("\n1 - Звіт")
        print("2 - Унікальні міста")
        print("3 - Топ посилок")
        print("4 - Вихід")

        command = input("Введіть команду: ")

        if command == "4":
            print("Вихід з програми")
            break

        print(handle_command(command, records))


if __name__ == "__main__":
    main()
