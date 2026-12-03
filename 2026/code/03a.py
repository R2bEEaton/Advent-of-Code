from helpers.datagetter import aocd_data_in
from helpers.matrix import from_grid

din, aocd_submit = aocd_data_in(split=False, numbers=False)

grid = from_grid(din)

squares = set()
for pos, val in grid:
    x, y = pos
    if val == "#":
        for s in range(1, max(grid.size) - x):
            if grid.get((x + s, y)) == "#" and grid.get((x + s, y + s)) == "#" and grid.get((x, y + s)) == "#":
                squares.add((x, y, s))

aocd_submit(len(squares))
