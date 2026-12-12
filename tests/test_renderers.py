from world import World
from renderers import SummaryRenderer

def test_summary_renders_singular_with_single_cell():
    world = World({(0, 0)}, generation=0)
    assert SummaryRenderer().render(world) == "Generation 0: 1 live cell"

def test_summary_renders_plural_with_no_cell():
    world = World({}, generation=1)
    assert SummaryRenderer().render(world) == "Generation 1: 0 live cells"

def test_summary_renders_plural_with_no_cell():
    world = World({(0, 0), (1, 1)}, generation=2)
    assert SummaryRenderer().render(world) == "Generation 2: 2 live cells"