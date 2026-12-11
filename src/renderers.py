def render_grid(world, alive_char, dead_char):
    rows = []
    for row in range(world.height()):
        line = ""
        for col in range(world.width()):
            if world.is_alive(row, col):
                line += alive_char
            else:
                line += dead_char
        rows.append(line)
    return "\n".join(rows)

class ClassicRenderer:
    def render(self, world, _):
        return render_grid(world, "O", ".")

class ContrastRenderer:
    def render(self, world, _):
        return render_grid(world, "X", "_")

class SummaryRenderer:
    def render(self, world, generation):
        living_cells = world.count()
        if living_cells == 1:
            return f"Generation {generation}: {living_cells} live cell"
        return f"Generation {generation}: {living_cells} live cells"