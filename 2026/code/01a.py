from helpers.datagetter import aocd_data_in
from collections import Counter
import math

din, aocd_submit = aocd_data_in(split=False, numbers=True)

d = [x[0] for x in din]
counts = Counter(d)
most_common = counts.most_common(3)

ans = math.prod([x[0] for x in most_common])

aocd_submit(ans)
