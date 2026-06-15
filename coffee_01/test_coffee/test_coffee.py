from coffee_01.coffee import (
    parse_float,
    parse_int,
    is_valid_rate,
    is_valid_price,
    calc_subtotal,
    calc_tax,
    calc_tip,
    calc_total,
    split_total,
    format_money,
)


def test_parse_float_valid():
    assert parse_float("3.14") == 3.14
    assert parse_float("2") == 2.0
    assert parse_float("-0.5") == -0.5


def test_parse_float_invalid(capsys):
    assert parse_float("abc") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD INPUT\n"
    assert parse_float("") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD INPUT\n"


def test_parse_int_valid():
    assert parse_int("10") == 10
    assert parse_int("-3") == -3


def test_parse_int_invalid(capsys):
    assert parse_int("3.14") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD INPUT\n"
    assert parse_int("ten") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD INPUT\n"
    assert parse_int("") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD INPUT\n"


def test_is_valid_rate():
    assert is_valid_rate(0.0) is True
    assert is_valid_rate(1.0) is True
    assert is_valid_rate(0.07) is True
    assert is_valid_rate(-0.01) is False
    assert is_valid_rate(1.01) is False


def test_is_valid_price():
    assert is_valid_price(0.0) is True
    assert is_valid_price(10.5) is True
    assert is_valid_price(-0.01) is False


def test_calc_subtotal():
    assert calc_subtotal([]) == 0.0
    assert calc_subtotal([1.0, 2.5, 3.5]) == 7.0


def test_calc_tax_and_tip():
    subtotal = 100.0
    assert round(calc_tax(subtotal, 0.07), 1) == 7.0
    assert round(calc_tip(subtotal, 0.20), 1) == 20.0


def test_calc_total():
    assert calc_total(10.0, 0.7, 2.0) == 12.7


def test_split_total_normal():
    assert split_total(10.0, 1) == 10.0
    assert split_total(10.0, 2) == 5.0


def test_split_total_zero_people_raises(capsys):
    assert split_total(10.0, 0) is None
    captured = capsys.readouterr()
    assert captured.out == "NO PEOPLE\n"


def test_format_money():
    assert format_money(0) == "$0.00"
    assert format_money(12.3) == "$12.30"
    assert format_money(12.3456) == "$12.35"
    assert format_money(-1.2) == "$-1.20"
