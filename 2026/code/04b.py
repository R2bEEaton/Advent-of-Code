from helpers.datagetter import aocd_data_in

din, aocd_submit = aocd_data_in(split=False, numbers=False)
din = din.replace("\n", "")


def matches(pat, lin):
    pat = list(pat)
    for i in range(len(lin)):
        p = pat[i%len(pat)]
        l = lin[i]
        if l != p and l != "?":
            if p == "?":
                pat[i%len(pat)] = l
                continue
            return False
    return True


for i in range(len(din)):
    tried = set()
    for j in range(1, len(din)):
        pat = din[i:i+j]
        if pat not in tried:
            tried.add(pat)
            if matches(pat, din):
                aocd_submit(j)
                exit()
