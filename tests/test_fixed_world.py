from test_utils import of_pattern, assert_pattern
from world import World

def test_neighbours_of_origin():
    world = World(3, 3)
    neighbours = world.neighbours(0, 0)
    print(world)
    print(neighbours)
    assert len(neighbours) == 3
    assert (1, 0) in neighbours
    assert (1, 1) in neighbours
    assert (0, 1) in neighbours

def test_next_generation_glider_becomes_block_at_edge():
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