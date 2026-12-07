from helpers.datagetter import aocd_data_in

din, aocd_submit = aocd_data_in(split=True, numbers=False)

unknown = set([x.split(" ")[0] for x in din])
known = dict()


def apply(rule):
    global unknown
    rule = rule.split(" ")
    if "at" in rule:
        known[rule[0]] = tuple(int(x) for x in rule[3].split(","))
    if "from" in rule and rule[4] in known:
        known[rule[0]] = tuple(known[rule[4]][i] + int(x) for i, x in enumerate(rule[2].split(",")))
    if "between" in rule and rule[3] in known and rule[5] in known:
        known[rule[0]] = tuple((known[rule[3]][i] + known[rule[5]][i]) // 2 for i in range(2))
    unknown -= known.keys()    

while "SHOVEL" not in known:
    for rule in din:
        apply(rule)
        #print(known)

aocd_submit(",".join([str(x) for x in known["SHOVEL"]]))
