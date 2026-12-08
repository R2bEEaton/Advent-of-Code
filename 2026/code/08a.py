from helpers.datagetter import aocd_data_in

din, aocd_submit = aocd_data_in(split=True, numbers=False)

seed, start, length = [x.split()[-1] for x in din]
start, length = int(start), int(length)

build = seed
n = 0
while len(build) < start + length:
    if n == 0:
        build += build[0]
    else:
        build += build[2*n:n-1:-1]
    n += 1

aocd_submit(build[start-1:start+length-1])
