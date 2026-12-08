from test_utils import of_pattern, assert_pattern
from world import World

def test_neighbours_of_origin():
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

def test_next_generation_block_wraps_around_edge():
    block = """0..0
               ....
               ....
               0..0"""
    world = World(4, 4, of_pattern(block), toroid = True)
    world = world.next_generation()
    assert world.count() == 4
    assert_pattern(world, block)

def test_next_generation_glider_wraps_around_edge():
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
