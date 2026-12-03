"""
Core math for the Planetary Weight Calculator.

The key idea
------------
Your MASS (how much matter you contain) is the same everywhere.
Your WEIGHT is the gravitational force on that mass:      W = m * g

On two different worlds the mass m is identical, so

    W_planet / W_earth = (m * g_planet) / (m * g_earth) = g_planet / g_earth

which rearranges into the formula the app uses:

    Planetary Weight = Earth Weight * (Planetary Gravity / Earth Gravity)

Notice that m cancels out, so the formula works in pounds OR kilograms.
"""

from __future__ import annotations

import math
from dataclasses import dataclass
from decimal import ROUND_HALF_UP, Decimal

from .data import BODIES, EARTH_GRAVITY, Body

# 1 pound (avoirdupois) = 0.45359237 kg exactly (international definition, 1959).
LB_TO_KG = 0.45359237

# Upper limits used by validation. The heaviest humans on record were well
# under these, so anything larger is almost certainly a typo.
MAX_WEIGHT = {"lb": 1500.0, "kg": 680.0}


class WeightInputError(ValueError):
    """Raised when the user's weight cannot be used for a calculation."""


def validate_weight(raw: object, unit: str) -> float:
    """Turn raw user input into a safe, positive float, or raise WeightInputError.

    Accepts numbers or numeric strings (e.g. "150", " 72.5 ", "1,200").
    Rejects: empty input, text, NaN/infinity, zero, negatives, and
    unrealistically large values.
    """
    if unit not in MAX_WEIGHT:
        raise WeightInputError(f"Unknown unit '{unit}'. Use 'lb' or 'kg'.")

    if raw is None or (isinstance(raw, str) and raw.strip() == ""):
        raise WeightInputError("Please enter your weight.")

    if isinstance(raw, bool):  # bool is a subclass of int; reject it explicitly
        raise WeightInputError("Please enter a number.")

    try:
        value = float(str(raw).replace(",", "").strip())
    except ValueError:
        raise WeightInputError("Please enter a number, such as 150 or 68.5.") from None

    if math.isnan(value) or math.isinf(value):
        raise WeightInputError("Please enter a real, finite number.")
    if value < 0:
        raise WeightInputError("Weight cannot be negative.")
    if value == 0:
        raise WeightInputError("Weight must be greater than zero.")
    if value > MAX_WEIGHT[unit]:
        raise WeightInputError(
            f"That is above {MAX_WEIGHT[unit]:,.0f} {unit}. Please check your entry."
        )
    return value


def round2(x: float) -> float:
    """Round to two decimal places, rounding halves UP (like you would by hand).

    Python's built-in round() uses 'banker's rounding' and binary floats, so
    round(2.675, 2) gives 2.67. Using Decimal avoids that surprise.
    """
    return float(Decimal(str(x)).quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def planetary_weight(earth_weight: float, planet_gravity: float,
                     earth_gravity: float = EARTH_GRAVITY) -> float:
    """Planetary Weight = Earth Weight * (Planetary Gravity / Earth Gravity).

    Returns the unrounded value; round only when displaying (see round2).
    """
    if earth_gravity <= 0:
        raise ValueError("Earth gravity must be positive.")
    return earth_weight * (planet_gravity / earth_gravity)


def to_kg(weight: float, unit: str) -> float:
    """Convert an Earth scale reading to kilograms (i.e. the person's mass)."""
    return weight * LB_TO_KG if unit == "lb" else weight


@dataclass(frozen=True)
class Result:
    """The answer for one world."""

    body: Body
    weight: float        # rounded to 2 dp, in the user's unit
    newtons: float       # true weight force in newtons, rounded to 2 dp
    multiplier: float    # g_planet / g_earth (unrounded)


def calculate_all(earth_weight: float, unit: str) -> list[Result]:
    """Compute the user's weight on every world in data.BODIES."""
    mass_kg = to_kg(earth_weight, unit)
    results = []
    for body in BODIES:
        multiplier = body.gravity / EARTH_GRAVITY
        results.append(
            Result(
                body=body,
                weight=round2(planetary_weight(earth_weight, body.gravity)),
                newtons=round2(mass_kg * body.gravity),   # W = m * g
                multiplier=multiplier,
            )
        )
    return results


def predicted_gravity_ratio(mass_ratio: float, diameter_ratio: float) -> float:
    """Newton's law of gravitation predicts g = G*M / R^2, so relative to Earth:

        g / g_earth = (M / M_earth) / (R / R_earth)^2

    Used in the Science tab to show WHY each planet's gravity is what it is.
    """
    return mass_ratio / diameter_ratio ** 2
