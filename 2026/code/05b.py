from helpers.datagetter import aocd_data_in
from collections import deque

din, aocd_submit = aocd_data_in(split=True, numbers=False)

buttons = din[0][1:-1].split("] [")

nums = set()


def process(screen, but):
    but = [c for c in but]
    if len(but) == 1:
        if screen != "0":
            if len(screen) > 3:
                return False
            screen += but[0]
        else:
            screen = but[0]
    if len(but) == 2:
        if but[0] == "*":
            a = str(int(screen) * int(but[1]))
            if len(a) > 4:
                return False
            screen = a
        else:
            a = str(int(int(screen) / int(but[1])))
            if len(a) > 4:
                return False
            screen = a
    if len(but) == 3:
        a = f"{int(screen):o}"
        if len(a) > 4:
            return False
        screen = a
    if len(but) == 4:
        if but[0] == "b":
            screen = screen[:-1]
            if screen == "":
                screen = "0"
        else:
            screen = screen.replace(but[0], but[3])
    return screen


seqs = set()

queue = deque([("0", but,) for but in buttons])
while queue:
    q = queue.popleft()
    s, q = q[0], q[1:]
    
    for but in buttons:
        t = process(s, but)
        if t == False or int(t) in nums:
            continue
        nums.add(int(t))
        new_seq = (t,) + q + (but,)
        queue.append(new_seq)

aocd_submit(sum(nums))
