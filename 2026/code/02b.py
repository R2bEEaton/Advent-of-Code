from helpers.datagetter import aocd_data_in
from collections import Counter

din, aocd_submit = aocd_data_in(split=True, numbers=False)

a = "roygbvroygbv"
pos = a[0]

ans = 0

opts = Counter([c for c in din[0]])

for c in din[0]:
    best_o = 0
    best_d = 0
    for o in opts:
        if opts[o] == 0:
            continue

        d = a.index(o, a.index(pos) + 1) - a.index(pos)
        if d > best_d:
            best_o = o
            best_d = d
    opts[best_o] -= 1
    ans += best_d
    pos = best_o

aocd_submit(ans)
