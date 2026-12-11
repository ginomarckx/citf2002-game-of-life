from renderers import ClassicRenderer, ContrastRenderer

class Game:
    def __init__(self, world, renderer = None):
        self._world = world
        self._renderer = renderer or ClassicRenderer()

    def render(self, world, generation):
        """Render the world into a string."""
        return self._renderer.render(world, generation)

    def run(self, generations):
        """Run the given number of generations on the world."""
        world = self._world
        outputs = []
        for generation in range(generations):
            world = world.next_generation()
            outputs.append(self.render(world, generation + 1))
        return outputs