def of_pattern(pattern):
    """Returns a list of coordinates based on a string pattern.
    Newlines will start a new row on the grid.
    Leading and trailing spaces are ignored.
    '0' is a living cell.
    Any non-whitespace character other than '0' is a dead cell.
    """
    return [
        (col, row)
        for row, line in enumerate(pattern.splitlines())
        for col, char in enumerate(line.strip())
        if char == '0'
    ]

def assert_pattern(world, pattern):
    """Asserts if a pattern of living cells is found in this world."""
    for (x, y) in of_pattern(pattern):
        print(f"({x},{y})")
        assert world.is_alive(x, y)