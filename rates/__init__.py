"""What it costs to send a parcel."""

BASE = {"north": 12, "south": 15}
PER_KG = 2
HEAVY = 20


def price(kg: float, zone: str) -> float:
    """The price in euros: the base price, two euros a kilo, and ten for a heavy parcel."""
    total = BASE[zone] + PER_KG * kg
    if kg >= HEAVY:
        total += 10
    return total
