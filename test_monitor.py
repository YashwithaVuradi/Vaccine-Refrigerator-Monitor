
import pytest
from monitor import FridgeMonitor


@pytest.fixture
def setup():
    alerts = []
    fridge = FridgeMonitor(
        "F1",
        lambda _id, level, minute: alerts.append((level, minute))
    )
    return fridge, alerts


@pytest.mark.parametrize("temperature", [2.0, 5.0, 8.0])
def test_safe_range_gives_no_alert(setup, temperature):
    fridge, alerts = setup
    fridge.add_reading(0, temperature)
    fridge.add_reading(30, temperature)
    assert alerts == []


@pytest.mark.parametrize("temperature", [1.9, 8.1])
def test_warning_after_30_minutes(setup, temperature):
    fridge, alerts = setup
    fridge.add_reading(0, temperature)
    fridge.add_reading(29, temperature)
    assert alerts == []
    fridge.add_reading(30, temperature)
    assert alerts == [("WARNING", 30)]


def test_safe_reading_restarts_the_count(setup):
    fridge, alerts = setup
    for minute, temperature in [(0, 9), (20, 5), (25, 9), (50, 9)]:
        fridge.add_reading(minute, temperature)
    assert alerts == []


def test_below_zero_is_critical_at_once(setup):
    fridge, alerts = setup
    fridge.add_reading(0, -0.1)
    assert alerts == [("CRITICAL", 0)]


def test_same_problem_alerts_only_once(setup):
    fridge, alerts = setup
    for minute in (0, 30, 40, 50):
        fridge.add_reading(minute, 9)
    assert alerts == [("WARNING", 30)]


def test_sensor_lost_after_30_minutes(setup):
    fridge, alerts = setup
    fridge.add_reading(0, 5)
    fridge.check_sensor(29)
    assert alerts == []
    fridge.check_sensor(30)
    assert alerts == [("SENSOR LOST", 30)]


def test_old_reading_is_rejected(setup):
    fridge, _ = setup
    fridge.add_reading(10, 5)
    with pytest.raises(ValueError):
        fridge.add_reading(5, 5)
