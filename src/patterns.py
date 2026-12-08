def block_at(x, y):
    """Create a list of coordinates for a block pattern at a given origin."""
    return [(x + col, y + row) for col in [0, 1] for row in [0, 1]]

def blinker_at(x, y):
    """Create a list of coordinates for a horizontal blinker pattern at a given origin."""
    return [(x + col, y) for col in range(3)]

def glider_at(x, y):
    """Create a list of coordinates for a starting glider pattern at a given origin."""
    glider = [(x + 1, y), (x + 2, y + 1)]
    glider.extend([(x + col, y + 2) for col in range(3)])
    return glider