from unitconv import convert_length


def test_km_to_m() -> None:
    assert convert_length(2, "km", "m") == 2000


def test_g_to_kg() -> None:
    from unitconv import convert_mass

    assert convert_mass(500, "g", "kg") == 0.5


def test_boiling_point() -> None:
    from unitconv import celsius_to_fahrenheit

    assert celsius_to_fahrenheit(100) == 212
