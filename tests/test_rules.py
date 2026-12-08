import pytest
from rules import ConwayRules, RuleBRules

@pytest.fixture(params=["Conway", "Rule B"])
def rules_class(request):
    return RuleBRules if request.param == "Rule B" else ConwayRules

def test_living_cell_with_0_neighbours_dies(rules_class):
    assert not rules_class().next_generation(True, 0)

def test_living_cell_with_2_neighbours_survives(rules_class):
    assert rules_class().next_generation(True, 2)

def test_living_cell_with_3_neighbours_survives(rules_class):
    assert rules_class().next_generation(True, 3)

def test_living_cell_with_5_neighbours_dies(rules_class):
    assert not rules_class().next_generation(True, 5)

def test_dead_cell_with_0_neighbours_stays_dead(rules_class):
    assert not rules_class().next_generation(False, 0)

def test_dead_cell_with_3_neighbours_regenerates(rules_class):
    assert rules_class().next_generation(False, 3)

def test_living_cell_with_4_neighbours_dies_with_conways_rules():
    assert not ConwayRules().next_generation(True, 4)

def test_living_cell_with_4_neighbours_survives_with_rule_b():
    assert RuleBRules().next_generation(True, 4)

def test_dead_cell_with_6_neighbours_stays_dead_with_conways_rules():
    assert not ConwayRules().next_generation(False, 6)

def test_dead_cell_with_6_neighbours_regenerates_with_rule_b():
    assert RuleBRules().next_generation(False, 6)
