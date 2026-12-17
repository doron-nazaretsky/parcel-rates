from rates import price


def test_a_parcel_to_the_north():
    assert price(3, "north") == 18


def test_a_parcel_to_the_south():
    assert price(3, "south") == 21
