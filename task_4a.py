#Core Network Backbone Analysis using CLRS Library

# Import
from adjacency_list_graph import AdjacencyListGraph
from mst import kruskal, get_total_weight, print_undirected_edges

#Defining dataset
vertices = ['A', 'B', 'C', 'D', 'E']
edges = [
    ('A', 'B', 4),
    ('A', 'C', 3),
    ('B', 'C', 2),
    ('B', 'D', 5),
    ('C', 'D', 7),
    ('C', 'E', 8),
    ('D', 'E', 6)
]

#Building graph using adjacency structure
G = AdjacencyListGraph(len(vertices), False, True)
for u, v, w in edges:
    G.insert_edge(vertices.index(u), vertices.index(v), w)

#Running MST algorithm
mst_graph = kruskal(G)

print("Core Network Backbone (MST edges):")
print_undirected_edges(mst_graph, vertices)

#Calculate total MST weight
mst_weight = get_total_weight(mst_graph)
print("\nTotal MST weight:", mst_weight)

#Determine which edges can be close

# Extract MST edge set
mst_edges = set()
for u in range(mst_graph.get_card_V()):
    for edge in mst_graph.get_adj_list(u):
        v = edge.get_v()
        if u < v:
            mst_edges.add((vertices[u], vertices[v]))

# Extract all original edges
all_edges = set()
for u, v, _ in edges:
    if vertices.index(u) < vertices.index(v):
        all_edges.add((u, v))
    else:
        all_edges.add((v, u))

# Calculate closable edges
closable_edges = all_edges - mst_edges

#Output
print("\nClosable sections (can be temporarily closed):")
for e in closable_edges:
    print(e)
