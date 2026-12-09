from unitconv import convert_length


def test_km_to_m() -> None:
    assert convert_length(2, "km", "m") == 2000
