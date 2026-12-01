from helpers.datagetter import aocd_data_in
from collections import Counter
import math

din, aocd_submit = aocd_data_in(split=False, numbers=True)

d = [x[0] for x in din]
counts = Counter(d)
counts = sorted(counts.keys(), key=lambda x: counts[x])

ans = math.prod(counts[:3])

aocd_submit(ans)
