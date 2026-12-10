class Game:
    def __init__(self, world, style = "classic"):
        self._world = world
        self._style = style

    def render(self, world):
        """Render the world into a string."""
        alive_char, dead_char = "O", "."
        rows = []
        for row in range(world.shape.height):
            line = ""
            for col in range(world.shape.width):
                if world.is_alive(row, col):
                    line += alive_char
                else:
                    line += dead_char
            rows.append(line)
        return "\n".join(rows)

    def run(self, generations):
        """Run the given number of generations on the world."""
        world = self._world
        outputs = []
        for generation in range(generations):
            world = world.next_generation()
            outputs.append(self.render(world))
        return outputs