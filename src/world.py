class World:
    "A world in Conway's Game of Life"
    
    def __init__(self, width, height, living_cells = {}):
        """Initialize a world.

        Args:
            width: the number of columns in the world.
            height: the number of rows in the world.
            living_cells: a set of (x, y) coordinates for live cells.

        Returns:
            A newly initialized world.
        """
        self.width = width
        self.height = height
        self._living_cells = set(living_cells)

    def is_alive(self, x, y):
        """Returns true if cell (x, y) is alive."""
        return (x, y) in self._living_cells

    def count(self):
        """Returns number of living cells in this world."""
        return len(self._living_cells)

    def next_generation(self):
        """Returns the next generation of the world."""
        living_cells = [(x, y) for x in range(self.width) for y in range(self.height) if self._next_generation_for_cell(x, y)]
        return World(self.width, self.height, set(living_cells))

    def _next_generation_for_cell(self, x, y):
        if self.is_alive(x, y):
            return self._count_neighbours(x, y) in [2, 3]
        return self._count_neighbours(x, y) == 3

    def _count_neighbours(self, x, y):
        return sum (n in self._living_cells for n in self._neighbours(x, y))

    def _neighbours(self, x, y):
        return [(col, row) for col in range(x - 1, x + 2) for row in range(y - 1, y + 2) if not (col == x and row == y)]
