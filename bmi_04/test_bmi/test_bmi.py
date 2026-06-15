import pytest

from bmi_04.bmi import parse_positive_in_range, compute_bmi, classify_bmi, format_bmi


def test_parse_positive_in_range_valid(capsys):
    assert parse_positive_in_range("70", 0, 500) == 70.0
    assert parse_positive_in_range("1.75", 0, 3) == 1.75
    captured = capsys.readouterr()
    assert captured.out == ""


def test_parse_positive_in_range_bad_text(capsys):
    assert parse_positive_in_range("abc", 0, 500) is None
    captured = capsys.readouterr()
    assert captured.out == "BAD TEXT\n"

    assert parse_positive_in_range("", 0, 3) is None
    captured = capsys.readouterr()
    assert captured.out == "BAD TEXT\n"


def test_parse_positive_in_range_out_of_range(capsys):
    assert parse_positive_in_range("0", 0, 500) is None
    captured = capsys.readouterr()
    assert captured.out == "OUT OF RANGE\n"

    assert parse_positive_in_range("-1", 0, 500) is None
    captured = capsys.readouterr()
    assert captured.out == "OUT OF RANGE\n"

    assert parse_positive_in_range("999", 0, 500) is None
    captured = capsys.readouterr()
    assert captured.out == "OUT OF RANGE\n"


def test_parse_positive_in_range_uses_validate_range(monkeypatch, capsys):
    import bmi_04.bmi as bmi_module

    def fake_validate_range(value: float, low: float, high: float) -> bool:
        return value > (low - 5)

    monkeypatch.setattr(bmi_module, "validate_range", fake_validate_range)

    assert bmi_module.parse_positive_in_range("-1", 0, 500) == -1.0
    captured = capsys.readouterr()
    assert captured.out == ""


def test_compute_bmi():
    bmi = compute_bmi(70.0, 1.75)
    assert bmi == pytest.approx(22.857142857, rel=1e-9)


def test_classify_bmi_edges():
    assert classify_bmi(18.4) == "underweight"
    assert classify_bmi(18.5) == "normal"
    assert classify_bmi(24.9) == "normal"
    assert classify_bmi(25.0) == "overweight"
    assert classify_bmi(29.9) == "overweight"
    assert classify_bmi(30.0) == "obese"


def test_format_bmi():
    assert format_bmi(22.84) == "22.8"
    assert format_bmi(22.85) == "22.9"
    assert format_bmi(0.0) == "0.0"
