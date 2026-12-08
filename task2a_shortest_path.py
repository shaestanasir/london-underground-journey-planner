import networkx as nx

# this creates a weighted, undirected graph
G = nx.Graph()

# Adding weighted edges same as our manual dataset
edges = [
    ('A', 'B', 5),
    ('A', 'C', 2),
    ('B', 'C', 1),
    ('B', 'D', 3),
    ('C', 'D', 8),
    ('C', 'E', 10),
    ('D', 'E', 2)
]

G.add_weighted_edges_from(edges)

# Computing the shortest path from A to E using Dijkstra’s algorithm
path = nx.dijkstra_path(G, source='A', target='E', weight='weight')
distance = nx.dijkstra_path_length(G, source='A', target='E', weight='weight')

print("Shortest path from A to E:", path)
print("Total journey time:", distance, "minutes")
