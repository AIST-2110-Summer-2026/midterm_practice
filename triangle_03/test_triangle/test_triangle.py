from triangle_03.triangle import parse_side, is_triangle, classify_triangle


def test_parse_side_valid(capsys):
    assert parse_side("3") == 3.0
    assert parse_side("4.5") == 4.5
    captured = capsys.readouterr()
    assert captured.out == ""


def test_parse_side_bad_text(capsys):
    assert parse_side("abc") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD TEXT\n"

    assert parse_side("") is None
    captured = capsys.readouterr()
    assert captured.out == "BAD TEXT\n"


def test_parse_side_non_positive(capsys):
    assert parse_side("0") is None
    captured = capsys.readouterr()
    assert captured.out == "Must be greater than 0\n"

    assert parse_side("-1") is None
    captured = capsys.readouterr()
    assert captured.out == "Must be greater than 0\n"


def test_parse_side_uses_validate_min(monkeypatch, capsys):
    import triangle_03.triangle as tri_module

    assert tri_module.parse_side("-1") is None
    capsys.readouterr()

    def fake_validate_min(value: float, min_value: float) -> bool:
        return value > -5

    monkeypatch.setattr(tri_module, "validate_min", fake_validate_min)

    assert tri_module.parse_side("-1") == -1.0
    captured = capsys.readouterr()
    assert captured.out == ""


def test_is_triangle():
    assert is_triangle(3, 4, 5) is True
    assert is_triangle(1, 1, 2) is False   # fails strict inequality
    assert is_triangle(0, 4, 5) is False
    assert is_triangle(-1, 4, 5) is False


def test_classify_triangle():
    assert classify_triangle(3, 3, 3) == "equilateral"
    assert classify_triangle(3, 3, 4) == "isosceles"
    assert classify_triangle(3, 4, 5) == "scalene"
    assert classify_triangle(1, 2, 3) == "not a triangle"
