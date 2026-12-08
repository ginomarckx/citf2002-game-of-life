import pytest

from world import World
from test_utils import of_pattern, assert_pattern

@pytest.fixture(params=[True, False])
def toroid(request):
    return request.param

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
