from world import World

def test_init():
    world = World(0, 0, {})
    assert world

def test_count_is_0_for_empty_world():
    world = World(0, 0, {})
    assert world.count() == 0

def test_count_is_2_for_world_with_2_living_cells():
    world = World(2, 2, {(0, 0), (1, 1)})
    assert world.count() == 2

def test_is_alive_is_true_for_living_cell():
    world = World(1, 1, {(0, 0)})
    assert world.is_alive(0, 0)

def test_is_alive_is_false_for_dead_cell():
    world = World(1, 1, {})
    assert not world.is_alive(0, 0)

def test_next_generation_block_is_block():
    world = World(4, 4, {(1, 1), (2, 1), (1, 2), (2, 2)})
    next_gen = world.next_generation()
    assert next_gen.count() == 4
    assert next_gen.is_alive(1, 1)
    assert next_gen.is_alive(2, 1)
    assert next_gen.is_alive(1, 2)
    assert next_gen.is_alive(2, 2)

def test_next_generation_blinker_is_rotated_blinker():
    world = World(3, 3, {(0, 1), (1, 1), (2, 1)})
    next_gen = world.next_generation()
    assert next_gen.count() == 3
    assert next_gen.is_alive(1, 0)
    assert next_gen.is_alive(1, 1)
    assert next_gen.is_alive(1, 2)

