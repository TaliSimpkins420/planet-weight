"""End-to-end tests that run the real Streamlit app headlessly with AppTest.

Run with:  pytest
"""

from pathlib import Path

from streamlit.testing.v1 import AppTest

APP = str(Path(__file__).resolve().parents[1] / "app.py")


def run_app() -> AppTest:
    at = AppTest.from_file(APP, default_timeout=30)
    at.run()
    assert not at.exception, at.exception
    return at


def test_app_loads_with_seven_tabs():
    at = run_app()
    labels = [t.label for t in at.tabs]
    assert len(labels) == 7
    for word in ("Home", "Calculator", "Comparison", "Facts", "Science", "About", "References"):
        assert any(word in label for label in labels)


def test_default_shows_results_and_no_error():
    at = run_app()
    assert len(at.error) == 0
    assert any("Your mass" in m.label for m in at.metric)


def test_negative_or_zero_weight_shows_error():
    at = run_app()
    at.number_input(key="weight").set_value(0.0).run()
    assert len(at.error) == 1
    assert "greater than zero" in at.error[0].value


def test_huge_weight_shows_error():
    at = run_app()
    at.number_input(key="weight").set_value(5000.0).run()
    assert len(at.error) == 1


def test_switching_units_converts_value():
    at = run_app()
    at.number_input(key="weight").set_value(180.0).run()
    at.radio(key="unit").set_value("kg").run()
    assert not at.exception
    assert abs(at.number_input(key="weight").value - 81.65) < 0.01
    at.radio(key="unit").set_value("lb").run()
    assert abs(at.number_input(key="weight").value - 180.0) < 0.02


def test_heaviest_is_jupiter_lightest_is_pluto():
    at = run_app()
    labels = [m.label for m in at.metric]
    assert "Heaviest: Jupiter" in labels
    assert "Lightest: Pluto" in labels
