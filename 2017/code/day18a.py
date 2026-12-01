from helpers.datagetter import aocd_data_in
from collections import defaultdict

din, aocd_submit = aocd_data_in(split=True, numbers=False)
regs = defaultdict(int)
last_played = None
pc = 0

while pc >= 0 and pc < len(din):
    line = din[pc].split()
    instr = line[0]
    A = line[1]
    B = line[2] if len(line) > 2 else None
    B = int(B) if B is not None and not B.isalpha() else regs[B]

    if instr == 'snd':
        last_played = regs[A]
    elif instr == 'set':
        regs[A] = B
    elif instr == 'add':
        regs[A] += B
    elif instr == 'mul':
        regs[A] *= B
    elif instr == 'mod':
        regs[A] %= B
    elif instr == 'rcv':
        if regs[A] != 0:
            aocd_submit(last_played)
            exit()
    elif instr == 'jgz':
        if regs[A] > 0:
            pc += B
            pc -= 1

    pc += 1