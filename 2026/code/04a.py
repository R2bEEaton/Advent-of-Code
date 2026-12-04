from helpers.datagetter import aocd_data_in
from itertools import product

din, aocd_submit = aocd_data_in(split=True, numbers=False)

ans = 0


def matches(pat, lin):
    for i in range(len(lin)):
        if lin[i] != pat[i%len(pat)] and lin[i] != "?":
            return False
    return True


for line in din:
    chars = set([c for c in line.replace("?", "")])
    if len(chars) == 0:
        ans += 1
        continue
    a = 0
    for i in range(1, len(line) + 1):
        for p in product(chars, repeat=i):
            pattern = "".join(p)
            l = len(pattern)
            if matches(pattern, line):
                a = i
                break
        if a != 0:
            break
    ans += a

aocd_submit(ans)
