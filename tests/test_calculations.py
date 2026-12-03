"""Unit tests for the math and validation.  Run with:  pytest"""

import math

import pytest

from planet_weight.calculations import (
    LB_TO_KG,
    WeightInputError,
    calculate_all,
    planetary_weight,
    predicted_gravity_ratio,
    round2,
    validate_weight,
)
from planet_weight.data import BODIES, BODY_BY_KEY, EARTH_GRAVITY


# ---------- the formula ----------

def test_assignment_example_180lb_on_mars_is_about_68():
    result = round2(planetary_weight(180, BODY_BY_KEY["mars"].gravity))
    assert result == 67.96
    assert round(result) == 68


def test_earth_weight_is_unchanged():
    for unit in ("lb", "kg"):
        earth = next(r for r in calculate_all(150, unit) if r.body.key == "earth")
        assert earth.weight == 150.00


@pytest.mark.parametrize("key, expected", [
    ("mercury", 56.63),   # 150 * 3.7 / 9.8
    ("venus", 136.22),    # 150 * 8.9 / 9.8
    ("moon", 24.49),      # 150 * 1.6 / 9.8
    ("jupiter", 353.57),  # 150 * 23.1 / 9.8
    ("saturn", 137.76),
    ("uranus", 133.16),
    ("neptune", 168.37),
    ("pluto", 9.18),
])
def test_known_values_for_150(key, expected):
    r = next(r for r in calculate_all(150, "lb") if r.body.key == key)
    assert r.weight == expected


def test_formula_is_unit_independent():
    """150 lb and its kg equivalent must give the same physical answer."""
    lb = {r.body.key: r.weight for r in calculate_all(150, "lb")}
    kg = {r.body.key: r.weight for r in calculate_all(150 * LB_TO_KG, "kg")}
    for key in lb:
        assert math.isclose(lb[key] * LB_TO_KG, kg[key], abs_tol=0.01)


def test_newtons_use_w_equals_m_g():
    r = next(r for r in calculate_all(70, "kg") if r.body.key == "earth")
    assert r.newtons == round2(70 * 9.8)


def test_all_ten_worlds_present():
    names = {b.name for b in BODIES}
    assert names == {"Mercury", "Venus", "Earth", "Moon", "Mars",
                     "Jupiter", "Saturn", "Uranus", "Neptune", "Pluto"}


def test_results_have_two_decimals():
    for r in calculate_all(123.456, "lb"):
        assert r.weight == round(r.weight, 2)


# ---------- rounding ----------

def test_round2_rounds_half_up():
    assert round2(2.675) == 2.68     # built-in round() gives 2.67
    assert round2(1.005) == 1.01
    assert round2(67.959183) == 67.96


# ---------- data sanity ----------

def test_gravity_ratios_agree_with_metric_values():
    """NASA's two tables should agree to within rounding (Pluto is the known outlier)."""
    for b in BODIES:
        tol = 0.012 if b.key == "pluto" else 0.006
        assert abs(b.gravity / EARTH_GRAVITY - b.gravity_ratio) <= tol, b.name


def test_inverse_square_prediction_for_rocky_worlds():
    for key in ("mercury", "venus", "moon", "mars"):
        b = BODY_BY_KEY[key]
        assert abs(predicted_gravity_ratio(b.mass_ratio, b.diameter_ratio) - b.gravity_ratio) < 0.01


def test_gas_giants_flagged_as_no_surface():
    for key in ("jupiter", "saturn", "uranus", "neptune"):
        assert BODY_BY_KEY[key].solid_surface is False


# ---------- validation ----------

@pytest.mark.parametrize("raw, unit, expected", [
    (150, "lb", 150.0),
    ("72.5", "kg", 72.5),
    (" 180 ", "lb", 180.0),
    ("1,200", "lb", 1200.0),
])
def test_valid_inputs(raw, unit, expected):
    assert validate_weight(raw, unit) == expected


@pytest.mark.parametrize("raw, unit", [
    (None, "lb"), ("", "lb"), ("   ", "kg"), ("abc", "lb"), ("12abc", "kg"),
    (-5, "lb"), ("-0.1", "kg"), (0, "lb"), (0.0, "kg"),
    (float("nan"), "lb"), (float("inf"), "kg"), ("inf", "lb"),
    (2000, "lb"), (700, "kg"), (True, "lb"),
    (150, "stone"),
])
def test_invalid_inputs_rejected(raw, unit):
    with pytest.raises(WeightInputError):
        validate_weight(raw, unit)
