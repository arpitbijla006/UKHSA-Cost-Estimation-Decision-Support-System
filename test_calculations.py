from utils.calculations import absolute_difference, percentage_change, scenario_cost

def test_absolute_difference():
    assert absolute_difference(100, 115) == 15

def test_percentage_change():
    assert percentage_change(100, 115) == 15

def test_zero_baseline():
    assert percentage_change(0, 10) is None

def test_scenario_cost():
    assert abs(scenario_cost(100, 10, 5) - 115) < 1e-9
