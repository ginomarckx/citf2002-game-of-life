"""Session 1 application entry point.

This starts successfully before the exercise, but does NOT implement Game of Life.
"""

from game import Game
from world import World
from board_shape import Fixed, Toroid
from rules import ConwayRules, RuleBRules
from patterns import block_at, blinker_at, glider_at

def main():
    print("CITF 2002 - Session 4: Game of Life")

    world = World(glider_at(2, 2), Toroid(5, 5))
    # world = World(glider_at(0, 0), Fixed(5, 5))

    game = Game(world)

    for output in game.run(2):
        print(output)
        print()

if __name__ == "__main__":
    main()
