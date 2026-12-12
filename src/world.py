from board_shape import Fixed
from rules import ConwayRules

class World:
    "A world in Conway's Game of Life"

    def __init__(self, living_cells = {}, shape = Fixed(10, 10), rules = ConwayRules(), generation = 0):
        """Initialize a world.

        Args:
            living_cells: list or set of cells that are alive in this generation.
            shape: the world's shape.
            rules: The ruleset to apply for calculating next generatings.

        Returns:
            A newly initialized world.
        """
        self._living_cells = set(living_cells)
        self._shape = shape
        self._rules = rules
        self._generation = generation

    def width(self):
        """Retiurns the width of the world"""
        return self._shape.width

    def height(self):
        """Returns the height of the world"""
        return self._shape.height

    def generation(self):
        """Returns the generation of this world"""
        return self._generation

    def is_alive(self, x, y):
        """Returns true if cell (x, y) is alive."""
        return (x, y) in self._living_cells

    def count(self):
        """Returns number of living cells in this world."""
        return len(self._living_cells)

    def next_generation(self):
        """Returns the next generation of the world."""
        living_cells = [(x, y) for x in range(self._shape.width) for y in range(self._shape.height) if self._next_generation_for_cell(x, y)]
        return World(living_cells, self._shape, self._rules, self._generation + 1)

    def _next_generation_for_cell(self, x, y):
        return self._rules.next_generation(self.is_alive(x, y), self._count_neighbours(x, y))

    def _count_neighbours(self, x, y):
        return len([(col, row) for (col, row) in self._shape.neighbours_of(x, y) if (col, row) in self._living_cells])