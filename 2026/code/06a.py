from helpers.datagetter import aocd_data_in
import networkx

din, aocd_submit = aocd_data_in(split=True, numbers=True)

G = networkx.Graph()

for l in din:
    l = [abs(i) for i in l]
    G.add_nodes_from(l)
    for n in l[1:]:
        G.add_edge(l[0], n)

ans = networkx.center(G)

aocd_submit(ans[0])
