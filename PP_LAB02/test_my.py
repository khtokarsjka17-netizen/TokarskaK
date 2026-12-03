import pytest
import sys
from pathlib import Path

sys.path.insert(
    0, str(Path(__file__).resolve().parents[1])
)

from variants.lab_12 import (
    clean_record,
    load_csv,
    to_json_text,
    from_json_text
)


def test_invalid_csv_row(tmp_path):
    file = tmp_path / "test.csv"

    file.write_text(
        "track,city,weight_kg,cost,status\n"
        "123,Київ,2,100,доставлено\n",
        encoding="utf-8"
    )

    records, errors = load_csv(file)

    assert len(records) == 0
    assert len(errors) == 1
    assert "Поле track" in errors[0]


def test_json_round_trip():
    records = [{
        "track": "1234567890",
        "city": "київ",
        "weight_kg": 2.0,
        "cost": 100.0,
        "status": "доставлено",
        "cost_per_kg": 50.0
    }]

    text = to_json_text(records)

    assert from_json_text(text) == records


def test_missing_file():
    with pytest.raises(FileNotFoundError):
        load_csv("missing_file.csv")