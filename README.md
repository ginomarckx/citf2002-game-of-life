# CITF 2002 - Session 1: Game of Life

**Build it with what you know.**

Welcome to Session 1 of Object-Oriented Programming and Software Design. Your task is to implement **Conway's Game of Life** using the Python skills you already have from CITF 2001.

This repository is a starting point, **not a solution**. The exercise deliberately does not prescribe a data representation, a set of functions, or a class hierarchy. You make those design decisions with your partner, then compare them with others.

## Before class: verify your environment

You need:

- Your working Python environment from CITF 2001.
- Your usual editor or IDE (for example, VS Code).
- Access to this repository and the Session 1 Student Workbook.

**No new packages or dependencies are required.** In particular, you do **not** need `pytest` for Session 1.

From the repository root, run:

```bash
python scripts/check_environment.py
```

On systems where the command is `python3`, use:

```bash
python3 scripts/check_environment.py
```

The script checks that Python can run and that the provided example patterns have valid dimensions and characters. It does not test or solve the game.

Then run:

```bash
python src/main.py
```

You should see a starter message. This confirms that the file can execute; the game is **not implemented yet**.

## Your challenge

Write a program that can:

1. Represent a finite rectangular world of live and dead positions.
2. Count the live neighbours of a location (at most eight).
3. Apply the four Game of Life rules to determine its next state.
4. Calculate an entire next generation using only the **current** generation (simultaneous updates).
5. Display or inspect enough information to verify that the result is correct.

For today's board, positions beyond the edge are considered **dead**; the board does **not** wrap.

Coordinates in the workbook are `(row, column)`, starting at `(0, 0)` in the upper-left corner.

### Implementation freedom

You can use lists, sets, dictionaries, or another sensible representation. You can organize the program into functions and other parts as you find useful. **There is no OOP requirement** and no recommended class structure.

The starter includes one placeholder `next_generation(world)` function purely as an entry point. You may change its parameters, return value, or location if your design justifies it. You may add whatever other functions or files you need.

## Suggested checkpoints

- [ ] Represent and display a starting world.
- [ ] Count neighbours correctly at the centre and at the boundary.
- [ ] Determine the next state of a location.
- [ ] Calculate the complete next generation without changing the input mid-calculation.
- [ ] Demonstrate the **Block** and **Blinker** examples from the workbook.
- [ ] Record at least one design decision and one difficulty in the Design Pressure Log.

## Reference patterns

Text files in `patterns/` use:

- `O` = live position
- `.` = dead position
- one line = one row, top to bottom
- the first character in each line = column 0

| File | Size | Purpose |
|---|---|---|
| `patterns/block.txt` | 5 x 5 | Stable pattern |
| `patterns/blinker.txt` | 5 x 5 | Oscillator |
| `patterns/beacon.txt` | 6 x 6 | Larger oscillator / stretch |
| `patterns/glider.txt` | 5 x 5 | Moving pattern / stretch |

These files contain **initial worlds**, not expected solutions. You may copy them into your chosen representation manually. Reading text files is not a requirement for this session.

Use the workbook's *Make the behaviour visible* examples to check the expected next generation.

## Keep a record of your design choices

As you work, notice:

- What data are you repeatedly passing between functions?
- Which parts of your program know the world representation?
- Where do you have repeated logic?
- What would be hardest to change?
- How do you know your solution is correct?

Do not feel obliged to fix every issue now. Keep your code and your Design Pressure Log; both are needed in Session 2.

## Working in pairs

Rotate **Driver** and **Navigator** roughly every 20-25 minutes. Both people should be able to explain the result. Use the pair-programming guide in your Student Workbook.

## Folder structure

```text
citf2002-session01-game-of-life/
  README.md
  .gitignore
  src/
    game_of_life.py
    main.py
  patterns/
    block.txt
    blinker.txt
    beacon.txt
    glider.txt
  scripts/
    check_environment.py
```

**Do not look for the 'ideal OOP implementation'.** The purpose of this first lab is to build something that works and gather real experience to use in subsequent sessions.
