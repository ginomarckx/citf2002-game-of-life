def render_grid(world, style):
    if style == "contrast":
        alive_char, dead_char = "X", "_"
    elif style == "classic":
        alive_char, dead_char = "O", "."
    else:
        raise ValueError("style must be one of [classic, contrast]")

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
