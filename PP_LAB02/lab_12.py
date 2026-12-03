def clean_record(raw):
    track = str(raw.get("track", "")).strip()
    city = str(raw.get("city", "")).strip()
    weight = str(raw.get("weight_kg", "")).strip()
    cost = str(raw.get("cost", "")).strip()
    status = str(raw.get("status", "")).strip()

    if len(track) != 10 or not track.isdigit():
        return "Поле track має складатися з 10 цифр."

    if not city:
        return "Порожнє поле city."

    try:
        weight_kg = float(weight)
    except ValueError:
        return "Поле weight_kg має бути числом від 0.001 до 100."

    if not 0.001 <= weight_kg <= 100:
        return "Поле weight_kg має бути числом від 0.001 до 100."

    try:
        cost_value = float(cost)
    except ValueError:
        return "Поле cost має бути числом не менше 0."

    if cost_value < 0:
        return "Поле cost має бути числом не менше 0."

    status = status.lower()

    if status not in ("доставлено", "у дорозі"):
        return "Поле status має бути одним із: доставлено, у дорозі."

    return {
        "track": track,
        "city": city.lower(),
        "weight_kg": weight_kg,
        "cost": cost_value,
        "status": status,
        "cost_per_kg": round(cost_value / weight_kg, 2)
    }


def load_csv(path):
    import csv

    records = []
    errors = []
    row_number = 0

    with open(path, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)

        expected_header = [
            "track",
            "city",
            "weight_kg",
            "cost",
            "status"
        ]

        if reader.fieldnames != expected_header:
            return [], ["Помилка: некоректний заголовок"]

        for raw in reader:
            if not any(
                str(value or "").strip()
                for value in raw.values()
            ):
                continue

            row_number += 1
            result = clean_record(raw)

            if isinstance(result, str):
                errors.append(
                    f"Рядок {row_number}: {result}"
                )
            else:
                records.append(result)

    return records, errors


def to_json_text(records):
    import json

    data = {"records": records}

    return json.dumps(
        data,
        indent=2,
        ensure_ascii=False
    )


def from_json_text(text):
    import json

    try:
        data = json.loads(text)
    except (json.JSONDecodeError, TypeError):
        raise ValueError("Некоректний JSON")

    if not isinstance(data, dict) or not isinstance(
        data.get("records"), list
    ):
        raise ValueError("Відсутній ключ records")

    fields = [
        "track",
        "city",
        "weight_kg",
        "cost",
        "status"
    ]

    for record in data["records"]:
        for field in fields:
            if not isinstance(record, dict) or field not in record:
                raise ValueError(f"Відсутнє поле {field}")

    return data["records"]

def to_csv_text(records):
    import csv
    import io

    fields = [
        "track",
        "city",
        "weight_kg",
        "cost",
        "status",
        "cost_per_kg"
    ]

    output = io.StringIO(newline="")
    writer = csv.DictWriter(
        output,
        fieldnames=fields,
        lineterminator="\n"
    )

    writer.writeheader()

    for record in records:
        row = {}

        for field in fields:
            value = record.get(field, "")

            if isinstance(value, bool):
                value = "так" if value else "ні"
            elif isinstance(value, float):
                value = f"{value:.2f}"

            row[field] = value

        writer.writerow(row)

    return output.getvalue()

def convert(src, dst):
    from pathlib import Path

    source = Path(src)
    destination = Path(dst)

    if source.suffix.lower() == ".csv":
        records, errors = load_csv(source)

        json_text = to_json_text(records)

        with open(destination, "w", encoding="utf-8") as file:
            file.write(json_text)

        read_count = len(records) + len(errors)
        written_count = len(records)
        skipped_count = len(errors)

    elif source.suffix.lower() == ".json":
        with open(source, "r", encoding="utf-8") as file:
            json_text = file.read()

        records = from_json_text(json_text)
        csv_text = to_csv_text(records)

        with open(
            destination, "w", encoding="utf-8", newline=""
        ) as file:
            file.write(csv_text)

        read_count = len(records)
        written_count = len(records)
        skipped_count = 0

    else:
        raise ValueError("Непідтримуваний формат")

    return (
        f"Прочитано: {read_count}, "
        f"записано: {written_count}, "
        f"пропущено: {skipped_count}"
    )


def summarize(records):
    result = {}

    for record in records:
        city = record["city"]
        cost = record["cost"]

        if city not in result:
            result[city] = {
                "count": 0,
                "sum": 0,
                "mean": 0
            }

        result[city]["count"] += 1
        result[city]["sum"] += cost

    for city in result:
        total = result[city]["sum"]
        count = result[city]["count"]

        result[city]["sum"] = round(total, 2)
        result[city]["mean"] = round(total / count, 2)

    return result


def main():
    print("Конвертер відправлень посилок")
    print("1 — CSV у JSON")
    print("2 — JSON у CSV")

    choice = input("Оберіть команду: ")

    if choice == "1":
        src = input("Введіть шлях до CSV-файлу: ")
        dst = input("Введіть шлях для JSON-файлу: ")

    elif choice == "2":
        src = input("Введіть шлях до JSON-файлу: ")
        dst = input("Введіть шлях для CSV-файлу: ")

    else:
        print("Невідома команда")
        return

    try:
        result = convert(src, dst)
        print(result)
    except FileNotFoundError:
        print("Файл не знайдено")
    except ValueError as error:
        print(error)


if __name__ == "__main__":
    main()
    
