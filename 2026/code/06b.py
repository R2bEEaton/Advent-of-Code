from helpers.datagetter import aocd_data_in
import matplotlib.pyplot as plt
import networkx as nx
from pyvis.network import Network
import numpy as np

din, aocd_submit = aocd_data_in(split=True, numbers=True)

G = nx.Graph()
#G.add_node(1, pos=(11, 20))
#G.add_node(2, pos=(10, 22))
#G.add_node(3, pos=(12, 20))
G.add_node(1, pos=(47, 30))
G.add_node(2, pos=(29, 59))
G.add_node(3, pos=(56, 35))

for l in din:
    l = [abs(i) for i in l]
    G.add_nodes_from(l)
    for n in l[1:]:
        G.add_edge(l[0], n)
    #G.add_node(a)

for node in G.nodes():
    G.nodes[node]["label"] = str(node)

print(len(nx.shortest_path(G, source=1, target=2026)))
print(len(nx.shortest_path(G, source=2, target=2026)))
print(len(nx.shortest_path(G, source=3, target=2026)))
print(nx.shortest_path(G, source=1, target=2026))
print(nx.shortest_path(G, source=2, target=2026))
print(nx.shortest_path(G, source=3, target=2026))
print(nx.check_planarity(G))

exit()

pos = nx.kamada_kawai_layout(G, scale=100)

nx.draw_networkx(G, pos)
#plt.show()


net = Network(height="600px", width="100%", bgcolor="#222222", font_color="white")

# 3. Load the NetworkX graph into PyVis
net.from_nx(G)

# 4. Add a UI panel to tweak physics/dragging behavior if desired
net.show_buttons(filter_=['physics'])

# 5. Generate and open the interactive HTML file
net.show("interactive_graph.html", notebook=False)