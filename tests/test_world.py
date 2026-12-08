import pytest

from world import World
from test_utils import of_pattern, assert_pattern

@pytest.fixture(params=["Fixed", "Toroid"])
def toroid(request):
    return request.param == "Toroid"


#
# Test basic world functionality
#

def test_init(toroid):
    world = World(0, 0, {}, toroid)
    assert world

def test_count_is_0_for_empty_world(toroid):
    world = World(0, 0, {}, toroid)
    assert world.count() == 0

def test_count_is_2_for_world_with_2_living_cells(toroid):
    pattern = """0.
                .0"""
    world = World(2, 2, of_pattern(pattern), toroid)
    assert world.count() == 2

def test_is_alive_is_true_for_living_cell(toroid):
    world = World(1, 1, of_pattern("0"), toroid)
    assert world.is_alive(0, 0)

def test_is_alive_is_false_for_dead_cell(toroid):
    world = World(1, 1, {}, toroid)
    assert not world.is_alive(0, 0)


#
# Test neighbours
#

def test_neighbours_of_origin_in_fixed_world():
    world = World(3, 3)
    neighbours = world.neighbours(0, 0)
    print(world)
    print(neighbours)
    assert len(neighbours) == 3
    assert (1, 0) in neighbours
    assert (1, 1) in neighbours
    assert (0, 1) in neighbours

def test_neighbours_of_origin_in_toroid_world():
    world = World(3, 3, {}, toroid = True)
    neighbours = world.neighbours(0, 0)
    assert len(neighbours) == 8
    assert (0, 1) in neighbours
    assert (0, 2) in neighbours
    assert (1, 0) in neighbours
    assert (1, 1) in neighbours
    assert (1, 2) in neighbours
    assert (2, 0) in neighbours
    assert (2, 1) in neighbours
    assert (2, 2) in neighbours

#
# Test next_generation
#

def test_next_generation_block_is_block(toroid):
    block = """....
                 .00.
                 .00.
                 ...."""
    world = World(4, 4, of_pattern(block), toroid)
    next_gen = world.next_generation()
    assert next_gen.count() == 4
    assert_pattern(next_gen, block)

def test_next_generation_blinker_is_rotated_blinker(toroid):
    blinker_horizontal = """.....
                 .....
                 .000.
                 .....
                 ....."""
    world = World(5, 5, of_pattern(blinker_horizontal), toroid)
    next_gen = world.next_generation()
    assert next_gen.count() == 3

    expected_blinker = """.....
                          ..0..
                          ..0..
                          ..0..
                          ....."""
    assert_pattern(next_gen, expected_blinker)

def test_next_generation_glider_becomes_block_at_edge_in_fixed_world():
    glider = """.0.
                ..0
                000"""
    
    glider_generations = [
        """...
           0.0
           .00""",
        """...
           ..0
           .00""",
        """...
           .00
           .00"""
    ]

    world = World(3, 3, of_pattern(glider))
    for i in range(len(glider_generations)):        
        world = world.next_generation()
        assert_pattern(world, glider_generations[i])
    assert world.count() == 4

def test_next_generation_block_wraps_around_edge_in_toroid_world():
    block = """0..0
               ....
               ....
               0..0"""
    world = World(4, 4, of_pattern(block), toroid = True)
    world = world.next_generation()
    assert world.count() == 4
    assert_pattern(world, block)

def test_next_generation_glider_wraps_around_edge_in_toroid_world():
    glider = """.....
                .....
                ...0.
                ....0
                ..000"""
    glider_generations = [
        """...0.
           .....
           .....
           ..0.0
           ...00""",
        """...00
           .....
           .....
           ....0
           ..0.0""",
        """...00
           .....
           .....
           ...0.
           0...0""",
        """0..00
           .....
           ....
           ....0
           0....""",
        """0...0
           ....0
           .....
           .....
           0..0."""
    ]

    world = World(5, 5, of_pattern(glider), toroid = True)
    for i in range(len(glider_generations)):
        print(f"Generation {i}, {world._living_cells}")
        world = world.next_generation()
        assert_pattern(world, glider_generations[i])
    assert world.count() == 5


#
# Test rules
#

@pytest.fixture(params=["Conway", "Rule B"])
def rule_b(request):
    return request.param == "Rule B"

def test_living_cell_with_0_neighbours_dies(rule_b):
    world = World(1, 1, of_pattern("0"), rule_b = rule_b)
    assert not world.next_generation().is_alive(0, 0)

def test_living_cell_with_2_neighbours_survives(rule_b):
    pattern = """00
                 0."""
    world = World(2, 2, of_pattern(pattern), rule_b = rule_b)
    assert world.next_generation().is_alive(0, 0)

def test_living_cell_with_3_neighbours_survives(rule_b):
    pattern = """00
                 00"""
    world = World(2, 2, of_pattern(pattern), rule_b = rule_b)
    assert world.next_generation().is_alive(0, 0)

def test_living_cell_with_5_neighbours_dies(rule_b):
    pattern = """000
                 000
                 ..."""
    world = World(3, 3, of_pattern(pattern), rule_b = rule_b)
    assert not world.next_generation().is_alive(1, 1)

def test_dead_cell_with_0_neighbours_stays_dead(rule_b):
    world = World(1, 1, of_pattern("."), rule_b = rule_b)
    assert not world.next_generation().is_alive(0, 0)

def test_dead_cell_with_3_neighbours_regenerates(rule_b):
    pattern = """000
                 ...
                 ..."""
    world = World(3, 3, of_pattern(pattern), rule_b = rule_b)
    assert world.next_generation().is_alive(1, 1)

def test_living_cell_with_4_neighbours_dies_with_conways_rules():
    pattern = """000
                 00.
                 ..."""
    world = World(3, 3, of_pattern(pattern))
    assert not world.next_generation().is_alive(1, 1)

def test_living_cell_with_4_neighbours_survives_with_rule_b():
    pattern = """000
                 00.
                 ..."""
    world = World(3, 3, of_pattern(pattern), rule_b = True)
    assert world.next_generation().is_alive(1, 1)

def test_dead_cell_with_6_neighbours_stays_dead_with_conways_rules():
    pattern = """000
                 ...
                 000"""
    world = World(3, 3, of_pattern(pattern))
    assert not world.next_generation().is_alive(1, 1)

def test_dead_cell_with_6_neighbours_regenerates_with_rule_b():
    pattern = """000
                 ...
                 000"""
    world = World(3, 3, of_pattern(pattern), rule_b = True)
    assert world.next_generation().is_alive(1, 1)
