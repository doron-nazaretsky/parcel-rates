"""What it costs to send a parcel."""

BASE = {"north": 12, "south": 15}
PER_KG = 2


def price(kg: float, zone: str) -> float:
    """The price in euros: the zone's base price, and two euros for every kilo."""
    return BASE[zone] + PER_KG * kg
