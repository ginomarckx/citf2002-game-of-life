from game import Game
from world import World
from board_shape import Fixed
from renderers import ContrastRenderer, SummaryRenderer
from patterns import block_at, blinker_at

def test_classic_rendering():
    world = World(block_at(1, 1), Fixed(5, 5))
    assert Game(world).run(1) == [".....\n.OO..\n.OO..\n.....\n....."]

def test_contrast_rendering():
    world = World(block_at(1, 1), Fixed(5, 5))
    assert Game(world, ContrastRenderer()).run(1) == ["_____\n_XX__\n_XX__\n_____\n_____"]

def test_two_generations():
    world = World(blinker_at(1, 2), Fixed(5, 5))
    output = Game(world).run(2)
    assert output == [".....\n.....\n.OOO.\n.....\n.....", ".....\n..O..\n..O..\n..O..\n....."]
    assert world.is_alive(1, 2)
    assert world.count() == 3

def test_zero_generations():
    world = World(block_at(1, 1), Fixed(5, 5))
    assert Game(world).run(0) == []

def test_symmary_rendering_for_single_cell():
    world = World(blinker_at(1, 2), Fixed(5, 5))
    assert Game(world, SummaryRenderer()).run(2) == ["Generation 1: 3 live cells", "Generation 2: 3 live cells"]