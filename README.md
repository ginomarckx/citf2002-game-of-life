# CITF 2002 - Session 4: Game of Life

**Change requests: rendering styles**

## About this checkpoint

The Game of Life application has been extended to support classic and contrast rendering styles. This new requirement introduces additional responsibilities into the existing implementation and provides an opportunity to examine how rendering and simulation behaviour are organized.

## Conway's Game of Life

Conway's Game of Life is a cellular automaton in which
a world consists of a rectangular grid of cells.

Each cell is either alive or dead. The world evolves
through successive generations according to a set
of rules.

### Neighbours

Each cell has up to eight neighbouring positions:

- Horizontally adjacent cells (left and right).
- Vertically adjacent cells (above and below).
- Diagonally adjacent cells.

A cell is not considered its own neighbour.

### Original Game of Life rules

The original rules defined by John Conway are:

1. **Underpopulation:** A living cell with fewer than
   two living neighbours dies.
2. **Survival:** A living cell with two or three living
   neighbours stays alive.
3. **Overpopulation:** A living cell with more than
   three living neighbours dies.
4. **Reproduction:** A dead cell with exactly three
   living neighbours becomes alive.

In all other circumstances, a dead cell remains dead.

| Living neighbours | Currently alive | Currently dead |
| --- | --- | --- |
| 0 or 1 | Dies | Stays dead |
| 2 | Survives | Stays dead |
| 3 | Survives | Becomes alive |
| 4 to 8 | Dies | Stays dead |

### Calculating the next generation

Every cell's next state must be calculated using
the state of the current generation.

All changes take effect simultaneously. Changing
cells while calculating their neighbours can produce
incorrect results.

### World boundaries

The initial implementation uses a finite rectangular
world with fixed boundaries. Positions outside the
world are considered dead.

Later checkpoints also support toroidal worlds,
where opposite edges wrap around and become adjacent.

Alternative evolution rules may also be supported.
These are variations on the original Game of Life
rules described above.

## Reference patterns

The text files in the `patterns/` directory contain
example initial worlds.

- `O` represents a living cell.
- `.` represents a dead cell.
- Each line represents one row of the world.

| File | Size | Behaviour |
| --- | --- | --- |
| `patterns/block.txt` | 5 x 5 | Stable pattern |
| `patterns/blinker.txt` | 5 x 5 | Oscillator |
| `patterns/beacon.txt` | 6 x 6 | Larger oscillator |
| `patterns/glider.txt` | 5 x 5 | Moving pattern |

These patterns can be used to explore and verify
the behaviour of the implementation.

## Run the application

From the repository root:

```bash
python src/main.py
```

Use `python3` instead of `python` if required by
your environment.

## Run the automated tests

Install pytest in your Python environment if needed:

```bash
python -m pip install pytest
```

Run the tests from the repository root:

```bash
python -m pytest
```

## Exercises

Refer to the Session 4 Student Workbook for exercises and instructions.

When working on the exercises, consider:

- Which parts of the implementation are responsible
  for which behaviour?
- What assumptions does the implementation make?
- How difficult would it be to accommodate a new
  requirement?
- How can you verify that the behaviour is correct?

Keep track of your design decisions and observations
in your Design Pressure Log.
