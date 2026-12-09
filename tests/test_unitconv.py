from unitconv import convert_length


def test_km_to_m() -> None:
    assert convert_length(2, "km", "m") == 2000


def test_g_to_kg() -> None:
    from unitconv import convert_mass

    assert convert_mass(500, "g", "kg") == 0.5


def test_boiling_point() -> None:
    from unitconv import celsius_to_fahrenheit

    assert celsius_to_fahrenheit(100) == 212


def test_unknown_length_from_unit() -> None:
    import pytest

    with pytest.raises(ValueError) as excinfo:
        convert_length(1, "mi", "m")
    assert str(excinfo.value) == "unknown length unit 'mi'; known units: cm, km, m"


def test_unknown_length_to_unit() -> None:
    import pytest

    with pytest.raises(ValueError) as excinfo:
        convert_length(1, "m", "mi")
    assert str(excinfo.value) == "unknown length unit 'mi'; known units: cm, km, m"


def test_unknown_mass_unit() -> None:
    import pytest
    from unitconv import convert_mass

    with pytest.raises(ValueError) as excinfo:
        convert_mass(1, "oz", "kg")
    assert str(excinfo.value) == "unknown mass unit 'oz'; known units: g, kg, lb"


def test_both_units_unknown_names_from_unit() -> None:
    import pytest

    with pytest.raises(ValueError) as excinfo:
        convert_length(1, "mi", "ft")
    assert str(excinfo.value) == "unknown length unit 'mi'; known units: cm, km, m"


def test_ml_to_l() -> None:
    from unitconv import convert_volume

    assert convert_volume(1500, "ml", "l") == 1.5


def test_gal_to_l() -> None:
    import pytest
    from unitconv import convert_volume

    assert convert_volume(2, "gal", "l") == pytest.approx(7.570823568)


def test_l_to_gal() -> None:
    import pytest
    from unitconv import convert_volume

    assert convert_volume(1, "l", "gal") == pytest.approx(0.264172052)


def test_unknown_volume_unit() -> None:
    import pytest
    from unitconv import convert_volume

    with pytest.raises(ValueError) as excinfo:
        convert_volume(1, "pt", "l")
    assert str(excinfo.value) == "unknown volume unit 'pt'; known units: gal, l, ml"
