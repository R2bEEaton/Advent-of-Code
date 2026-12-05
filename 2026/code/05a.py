from helpers.datagetter import aocd_data_in
from itertools import product

din, aocd_submit = aocd_data_in(split=True, numbers=False)


buttons = din[0][1:-1].split("] [")

#print(buttons)
nums = set()

for butts in product(buttons, repeat=3):
    screen = "0"
    #print(butts)
    for but in butts:
        #print(screen)
        but = [c for c in but]
        if len(but) == 1:
            #print("len 1")
            if screen != "0":
                screen += but[0]
            else:
                screen = but[0]
        if len(but) == 2:
            #print("len 2")
            if but[0] == "*":
                screen = str(int(screen) * int(but[1]))
            else:
                screen = str(int(int(screen) / int(but[1])))
        if len(but) == 3:
            #print("len 3")
            screen = f"{int(screen):o}"
        if len(but) == 4:
            #print("len 4")
            if but[0] == "b":
                screen = screen[:-1]
                if screen == "":
                    screen = "0"
            else:
                screen = screen.replace(but[0], but[3])
    #print(int(screen))
    nums.add(int(screen))

aocd_submit(sum(nums))
