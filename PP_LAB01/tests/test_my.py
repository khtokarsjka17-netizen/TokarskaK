from variants.lab_12 import (
    parse_line,
    load_records,
    summarize,
    unique_values,
    top_n,
)


def test_parse_line():
    result = parse_line(
        "1234567890;Київ;2.5;150.0;доставлено"
    )

    assert result["city"] == "Київ"
    assert result["price"] == 150.0


def test_load_records():
    lines = [
        "1234567890;Київ;2.5;150.0;доставлено",
        "12345;Київ;2.5;150.0;доставлено",
    ]

    records, errors = load_records(lines)

    assert len(records) == 1
    assert len(errors) == 1


def test_summarize():
    records = [
        {
            "tracking_num": "1",
            "city": "Київ",
            "weight": 1.0,
            "price": 100.0,
            "status": "доставлено",
            "is_heavy": False,
        }
    ]

    result = summarize(records)

    assert result["Київ"]["count"] == 1
    assert result["Київ"]["total"] == 100.0


def test_unique_values():
    records = [
        {"city": "Київ"},
        {"city": "Львів"},
        {"city": "Київ"},
    ]

    assert unique_values(records) == ["Київ", "Львів"]


def test_top_n():
    records = [
        {
            "tracking_num": "1",
            "city": "Київ",
            "weight": 1,
            "price": 100,
            "status": "доставлено",
            "is_heavy": False,
        },
        {
            "tracking_num": "2",
            "city": "Львів",
            "weight": 1,
            "price": 500,
            "status": "доставлено",
            "is_heavy": False,
        },
    ]

    result = top_n(records, 1)

    assert result[0]["tracking_num"] == "2"