from world import World
from renderers import SummaryRenderer

def test_summary_renders_singular_with_single_cell():
    world = World({(0, 0)})
    assert SummaryRenderer().render(world, 1) == "Generation 1: 1 live cell"

def test_summary_renders_plural_with_no_cell():
    world = World({})
    assert SummaryRenderer().render(world, 1) == "Generation 1: 0 live cells"

def test_summary_renders_plural_with_no_cell():
    world = World({(0, 0), (1, 1)})
    assert SummaryRenderer().render(world, 1) == "Generation 1: 2 live cells"