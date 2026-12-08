from helpers.datagetter import aocd_data_in
import math

din, aocd_submit = aocd_data_in(split=True, numbers=False)

seed, start, length = [x.split()[-1] for x in din]
start, length = int(start), int(length)
start += 100000000000000


def where_from(n):
    # what step would I be on in a number this high
    # where would I have gotten that number from then
    # repeat
    if n >= len(seed):
        step = math.ceil((-1 + math.sqrt(1 + 8 * (n - len(seed)))) / 2)
        #print(step)
        # which means it came from somewhere in string at [step:step*2] backwards

        goes_to = len(seed) + ((step) * (step + 1) / 2)

        comes_from = step + (goes_to - n)

        return where_from(comes_from)
    return seed[int(n) - 1]


build = ""
for i in range(start, start + length):
    build += where_from(i)

aocd_submit(build)
