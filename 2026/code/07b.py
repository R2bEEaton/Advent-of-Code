from helpers.datagetter import aocd_data_in
import sympy as sp

din, aocd_submit = aocd_data_in(split=True, numbers=False)

vars = dict()
for l in din:
    l = l.split(" ")
    vars[f"{l[0]}_x"] = sp.symbols(f"{l[0]}_x")
    vars[f"{l[0]}_y"] = sp.symbols(f"{l[0]}_y")
    if "from" in l:
        vars[f"{l[4]}_x"] = sp.symbols(f"{l[4]}_x")
        vars[f"{l[4]}_y"] = sp.symbols(f"{l[4]}_y")
    if "between" in l:
        vars[f"{l[3]}_x"] = sp.symbols(f"{l[3]}_x")
        vars[f"{l[3]}_y"] = sp.symbols(f"{l[3]}_y")
        vars[f"{l[5]}_x"] = sp.symbols(f"{l[5]}_x")
        vars[f"{l[5]}_y"] = sp.symbols(f"{l[5]}_y")

eqs = []
for l in din:
    l = l.split(" ")
    if "at" in l:
        eqs.append(vars[f"{l[0]}_x"] - int(l[3].split(",")[0]))
        eqs.append(vars[f"{l[0]}_y"] - int(l[3].split(",")[1]))
    if "from" in l:
        eqs.append(vars[f"{l[0]}_x"] - vars[f"{l[4]}_x"] - int(l[2].split(",")[0]))
        eqs.append(vars[f"{l[0]}_y"] - vars[f"{l[4]}_y"] - int(l[2].split(",")[1]))
    if "between" in l:
        eqs.append(vars[f"{l[0]}_x"] - ((vars[f"{l[3]}_x"] + vars[f"{l[5]}_x"]) / 2))
        eqs.append(vars[f"{l[0]}_y"] - ((vars[f"{l[3]}_y"] + vars[f"{l[5]}_y"]) / 2))

A, b = sp.linear_eq_to_matrix(eqs, vars.values())

sol = A.gauss_jordan_solve(b)
sol = sol[0]

aocd_submit(f"{sol[list(vars.keys()).index("X_x")]},{sol[list(vars.keys()).index("X_y")]}")
