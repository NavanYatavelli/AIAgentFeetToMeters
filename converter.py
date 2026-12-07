"""Exact feet-to-meters conversion logic."""
from decimal import Decimal

FACTOR = Decimal("0.3048")

def feet_to_meters(feet: Decimal) -> Decimal:
    return feet * FACTOR
