from helpers.datagetter import aocd_data_in

din, aocd_submit = aocd_data_in(split=True, numbers=False)

a = "roygbvroygbv"
pos = a[0]

ans = 0
for c in din[0]:
    ans += a.index(c, a.index(pos) + 1) - a.index(pos)
    pos = c

aocd_submit(ans)
