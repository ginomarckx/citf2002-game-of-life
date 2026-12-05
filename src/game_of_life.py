"""CITF 2002 - Session 1: Conway's Game of Life.

Use Python concepts you already know.

You decide how to represent the world and organize the program.
No specific class design is required.
"""

def create_empty_world(rows, columns):
    """Create a new world with the given number of rows and columns.
    """
    world = []
    for x in range(columns):
        column = []
        for y in range(rows):
            column.append(0)
        world.append(column)
    return world

def add_block(world, x, y):
    """Create a block pattern in the world at the given row and column.
    """
    world[x][y] = 1
    world[x][y + 1] = 1
    world[x + 1][y] = 1
    world[x + 1][y + 1] = 1

def add_blinker(world, x, y):
    """Create a blinker pattern in the world at the given row and column.
    """
    world[x][y] = 1
    world[x + 1][y] = 1
    world[x + 2][y] = 1

def next_generation(world):
    """Calculate the next generation from the current world.
    """
    new_world = create_empty_world(len(world[0]), len(world))
    for x in range(len(world)):
        for y in range(len(world[0])):
            neighbours = calculate_neighbours(world, x, y)
            if world[x][y] == 1:
                if neighbours > 1 and neighbours < 4:
                    new_world[x][y] = 1
            elif neighbours == 3:
                new_world[x][y] = 1
    return new_world

def is_cell_alive(world, x, y):
    """Check if a cell is alive in the world.
    """
    return world[x][y] == 1

def calculate_neighbours(world, x, y): 
    """Calculate the number of live neighbours for a given cell in the world.
    """
    neighbours = 0
    for col in range(x - 1, x + 2):
        for row in range(y - 1, y + 2):
            if (x == col and y == row) or x < 0 or y < 0 or col >= len(world) or row >= len(world[0]):
                continue
            neighbours += world[col][row]
    return neighbours