class World:
    "A world in Conway's Game of Life"

    def __init__(self, width, height, living_cells = {}, toroid = False, rule_b = False):
        """Initialize a world.

        Args:
            width: the number of columns in the world.
            height: the number of rows in the world.
            living_cells: a set of (x, y) coordinates for live cells.
            toroid: if True, neighbours over the edge wrap to the opposite side.
            rule_b: if True, the world uses rule_b instead of Conway's rules.

        Returns:
            A newly initialized world.
        """
        self.width = width
        self.height = height
        self._living_cells = set(living_cells)
        self._toroid = toroid
        self._rule_b = rule_b

    def is_alive(self, x, y):
        """Returns true if cell (x, y) is alive."""
        return (x, y) in self._living_cells

    def count(self):
        """Returns number of living cells in this world."""
        return len(self._living_cells)

    def next_generation(self):
        """Returns the next generation of the world."""
        living_cells = [(x, y) for x in range(self.width) for y in range(self.height) if self._next_generation_for_cell(x, y)]
        return World(self.width, self.height, set(living_cells), toroid = self._toroid)

    def neighbours(self, x, y):
        """Returns a list of all neighbouring cell coordinates."""
        if self._toroid:
            return list(map(lambda n: ((self.width + n[0]) % self.width, (self.height + n[1]) % self.height), self._neighbours(x, y)))
        return [(col, row) for (col, row) in self._neighbours(x, y) if 0 <= col < self.width and 0 <= row < self.height]

    def _neighbours(self, x, y):
        return [(col, row) for col in range(x - 1, x + 2) for row in range(y - 1, y + 2) if not (col == x and row == y)]

    def _next_generation_for_cell(self, x, y):
        if self.is_alive(x, y):
            if self._rule_b:
                return self._count_neighbours(x, y) in [2, 3, 4]
            else:
                return self._count_neighbours(x, y) in [2, 3]
        if self._rule_b:
            return self._count_neighbours(x, y) in [3, 6]
        else:
            return self._count_neighbours(x, y) == 3

    def _count_neighbours(self, x, y):
        return sum (n in self._living_cells for n in self.neighbours(x, y))