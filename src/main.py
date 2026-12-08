"""Session 1 application entry point.

This starts successfully before the exercise, but does NOT implement Game of Life.
"""

from world import World
from board_shape import Fixed, Toroid
from patterns import block_at, blinker_at, glider_at

def print_world(world):
    """Print the world to the console."""
    for y in range(world.shape.height):
        for x in range(world.shape.width):
            print("0" if world.is_alive(x, y) else ".", end = "")
        print()

def run_generations(world, generations):
    """Run the given number of generations on the world."""
    for i in range(generations):
        print(f"\nGeneration {i + 1}:")
        world = world.next_generation()
        print_world(world)

def main():
    print("CITF 2002 - Session 2: Game of Life")

    world = World(glider_at(2, 2), Toroid(5, 5))
    # world = World(glider_at(0, 0), Fixed(5, 5))

    print("\nInitial world:")
    print_world(world)

    print(f"Is cell (2, 2) alive? {world.is_alive(2, 2)}")
    print(f"Is cell (2, 3) alive? {world.is_alive(2, 3)}")

    run_generations(world, 5)

if __name__ == "__main__":
    main()
