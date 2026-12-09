import pytest

from unitconv.__main__ import main


def test_km_to_m(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["2", "km", "m"]) == 0
    assert capsys.readouterr().out == "2000.0\n"


def test_g_to_kg(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["500", "g", "kg"]) == 0
    assert capsys.readouterr().out == "0.5\n"


def test_unknown_unit(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["2", "km", "furlong"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "unknown unit: furlong\n"


def test_different_dimensions(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["2", "km", "kg"]) == 1
    captured = capsys.readouterr()
    assert captured.out == ""
    assert captured.err == "cannot convert km to kg\n"


def test_ml_to_l(capsys: pytest.CaptureFixture[str]) -> None:
    assert main(["1500", "ml", "l"]) == 0
    assert capsys.readouterr().out == "1.5\n"
