"""Session 1 application entry point.

This starts successfully before the exercise, but does NOT implement Game of Life.
"""

from game_of_life import add_blinker, add_block, create_empty_world, is_cell_alive, next_generation

def print_world(world):
    """Print the world to the console.
    """
    for y in range(len(world[0])):
        for x in range(len(world)):
            if world[x][y] == 1:
                print("0", end="")
            else:
                print(".", end="")
        print()

def run_generations(world, generations):
    """Run the given number of generations on the world.
    """
    for i in range(generations):
        print(f"\nGeneration {i + 1}:")
        world = next_generation(world)
        print_world(world)

def main():
    print("CITF 2002 - Session 1: Game of Life")

    # TODO: Choose a representation for a starting world.
    # TODO: Calculate the next generation with your implementation.
    # TODO: Display or otherwise verify the result.
    # You are free to reorganize these files as your design evolves.

    world = create_empty_world(5, 5)
    # add_block(world, 1, 1)
    add_blinker(world, 1, 2)

    print("\nInitial world:")
    print_world(world)

    print(f"Is cell (2, 2) alive? {is_cell_alive(world, 2, 2)}")
    print(f"Is cell (2, 3) alive? {is_cell_alive(world, 2, 3)}")

    run_generations(world, 5)

if __name__ == "__main__":
    main()
