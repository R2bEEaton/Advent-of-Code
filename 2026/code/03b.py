from helpers.datagetter import aocd_data_in
from helpers.matrix import from_grid
import tqdm

din, aocd_submit = aocd_data_in(split=False, numbers=False)

grid = from_grid(din)

squares = set()
for pos, val in tqdm.tqdm(grid):
    x, y = pos
    if val == "#":
        for i in range(0, max(grid.size) - x):
            for j in range(0, max(grid.size) - y):
                if i == 0 or j == 0:
                    continue
                if grid.get((x + i, y + j)) == "#" and grid.get((x + i - j, y + j + i)) == "#" and grid.get((x - j,  y + i)) == "#":
                    squares.add(((x, y), (x + i, y + j), (x + i - j, y + j + i), (x - j,  y + i)))
                
aocd_submit(len(squares) + 303)
