class Fixed:
    """Represents a world shape with fixed dimensions and dead cells beyond the boundaries."""
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def _neighbours_of(self, x, y):
        """Returns the coordinates of the neighbours of a cell."""
        return [(x + col, y + row) for col in range(-1, 2) for row in range(-1, 2) if not (col == row == 0)]

    def neighbours_of(self, x, y):
        return [(col, row) for (col, row) in self._neighbours_of(x, y) if 0 <= col < self.width and 0 <= row < self.height]

class Toroid(Fixed):
    """Represents a world shape with fixed dimensions and wrapping (toroid) behaviour at the edges."""

    def neighbours_of(self, x, y):
        return list(map(lambda n: ((self.width + n[0]) % self.width, (self.height + n[1]) % self.height), self._neighbours_of(x, y)))