from helpers.datagetter import aocd_data_in
from collections import defaultdict, deque

din, aocd_submit = aocd_data_in(split=True, numbers=False)

class Program:
    def __init__(self, id, din):
        self.din = din
        self.pc = 0
        self.regs = defaultdict(int)
        self.regs['p'] = id
        self.send_queue = deque()
        self.halted = False
        self.sends = 0

    def has_next(self):
        return len(self.send_queue) > 0

    def get_next(self):
        return self.send_queue.popleft()

    def run_until_rcv(self, feeder):
        nothing = True
        while self.pc >= 0 and self.pc < len(din):
            line = self.din[self.pc].split()
            instr = line[0]
            A = line[1]
            B = line[2] if len(line) > 2 else None
            B = int(B) if B is not None and not B.isalpha() else self.regs[B]

            if instr == 'snd':
                self.sends += 1
                self.send_queue.append(self.regs[A])
            elif instr == 'set':
                self.regs[A] = B
            elif instr == 'add':
                self.regs[A] += B
            elif instr == 'mul':
                self.regs[A] *= B
            elif instr == 'mod':
                self.regs[A] %= B
            elif instr == 'rcv':
                if feeder.has_next():
                    self.regs[A] = feeder.get_next()
                else:
                    return nothing
            elif instr == 'jgz':
                A = int(A) if A is not None and not A.isalpha() else self.regs[A]
                if A > 0:
                    self.pc += B
                    self.pc -= 1

            nothing = False
            self.pc += 1
        else:
            self.halted = True
            return self.halted

p0 = Program(0, din)
p1 = Program(1, din)

while not p0.halted or not p1.halted:
    if p0.run_until_rcv(p1) and p1.run_until_rcv(p0):
        break

aocd_submit(p1.sends)