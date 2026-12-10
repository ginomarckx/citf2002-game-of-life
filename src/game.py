from renderers import render_grid

class Game:
    def __init__(self, world, style = "classic"):
        self._world = world
        self._style = style

    def render(self, world):
        """Render the world into a string."""
        return render_grid(world, self._style)

    def run(self, generations):
        """Run the given number of generations on the world."""
        world = self._world
        outputs = []
        for generation in range(generations):
            world = world.next_generation()
            outputs.append(self.render(world))
        return outputs