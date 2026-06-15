from loan_02.loan import (
    parse_float,
    calculate_interest,
    calculate_total,
    classify_risk,
    format_money,
)


def test_parse_float(capsys):
    assert parse_float("10.5") == 10.5
    assert parse_float("2") == 2.0

    assert parse_float("abc") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD TEXT\n"

    assert parse_float("") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD TEXT\n"

    assert parse_float("-10") is None
    captured = capsys.readouterr()
    assert captured.out == "Must be greater than 0\n"

def test_parse_float_uses_validate_positive(monkeypatch, capsys):
    import loan_02.loan as loan_module

    assert loan_module.parse_float("-1") is None
    captured = capsys.readouterr()
    assert captured.out == "Must be greater than 0\n"

    def fake_validate_positive(x: float) -> bool:
        return x > -5

    monkeypatch.setattr(loan_module, "validate_positive", fake_validate_positive)

    assert loan_module.parse_float("-1") == -1.0
    captured = capsys.readouterr()
    assert captured.out == "" 

    assert loan_module.parse_float("-10") is None
    captured = capsys.readouterr()
    assert captured.out == "Must be greater than 0\n"

def test_calculate_interest():
    assert calculate_interest(1000, 0.05, 2) == 100.0
    assert calculate_interest(500, 0.10, 1) == 50.0


def test_calculate_total():
    assert calculate_total(1000, 100) == 1100
    assert calculate_total(500, 50) == 550


def test_classify_risk():
    assert classify_risk(0.02) == "low risk"
    assert classify_risk(0.05) == "moderate risk"
    assert classify_risk(0.07) == "high risk"
    assert classify_risk(0.15) == "high risk"


def test_format_money():
    assert format_money(0) == "$0.00"
    assert format_money(12.3) == "$12.30"
    assert format_money(12.345) == "$12.35"
    assert format_money(-5.5) == "$-5.50"
