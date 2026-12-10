import pytest

from world import World
from board_shape import Fixed, Toroid
from test_utils import of_pattern, assert_pattern

@pytest.fixture(params=["Fixed", "Toroid"])
def shape_class(request):
    return Toroid if request.param == "Toroid" else Fixed

#
# Test basic world functionality
#

def test_count_is_0_for_empty_world(shape_class):
    world = World({}, shape_class(0, 0))
    assert world.count() == 0

def test_count_is_2_for_world_with_2_living_cells(shape_class):
    pattern = """0.
                .0"""
    world = World(of_pattern(pattern), shape_class(2, 2))
    assert world.count() == 2

def test_is_alive_is_true_for_living_cell(shape_class):
    world = World(of_pattern("0"), shape_class(1, 1))
    assert world.is_alive(0, 0)

def test_is_alive_is_false_for_dead_cell(shape_class):
    world = World({}, shape_class(1, 1))
    assert not world.is_alive(0, 0)

#
# Test next generation
#

def test_next_generation_block_is_block(shape_class):
    block = """....
                 .00.
                 .00.
                 ...."""
    world = World(of_pattern(block), shape_class(4, 4))
    next_gen = world.next_generation()
    assert next_gen.count() == 4
    assert_pattern(next_gen, block)

def test_next_generation_blinker_is_rotated_blinker(shape_class):
    blinker_horizontal = """.....
                 .....
                 .000.
                 .....
                 ....."""
    world = World(of_pattern(blinker_horizontal), shape_class(5, 5))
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

    world = World(of_pattern(glider), Fixed(3, 3))
    for i in range(len(glider_generations)):        
        world = world.next_generation()
        assert_pattern(world, glider_generations[i])
    assert world.count() == 4

def test_next_generation_block_wraps_around_edge_in_toroid_world():
    block = """0..0
               ....
               ....
               0..0"""
    world = World(of_pattern(block), Toroid(4, 4))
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

    world = World(of_pattern(glider), Toroid(5, 5))
    for i in range(len(glider_generations)):
        print(f"Generation {i}, {world._living_cells}")
        world = world.next_generation()
        assert_pattern(world, glider_generations[i])
    assert world.count() == 5
