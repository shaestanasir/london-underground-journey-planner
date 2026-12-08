import importlib.util
import sys
import os

# Setup Paths
base_folder = os.path.dirname(__file__)
base_path = os.path.join(base_folder, "clrsPython")

# Adding all subfolders inside clrsPython to sys.path
for root, dirs, files in os.walk(base_path):
    if root not in sys.path:
        sys.path.append(root)

# Import BFS and AdjacencyListGraph dynamically
chapter20_path = os.path.join(base_path, "chapter 20", "bfs.py")
utility_path = os.path.join(base_path, "Utility functions", "adjacency_list_graph.py")

# Load adjacency_list_graph
spec_graph = importlib.util.spec_from_file_location("adjacency_list_graph", utility_path)
graph_module = importlib.util.module_from_spec(spec_graph)
sys.modules["adjacency_list_graph"] = graph_module
spec_graph.loader.exec_module(graph_module)

# Load bfs
spec_bfs = importlib.util.spec_from_file_location("bfs", chapter20_path)
bfs_module = importlib.util.module_from_spec(spec_bfs)
sys.modules["bfs"] = bfs_module
spec_bfs.loader.exec_module(bfs_module)

AdjacencyListGraph = graph_module.AdjacencyListGraph
bfs = bfs_module.bfs

# Task 3(a)
print("\n=== Task 3(a): Journey Planner — Fewest Stops ===\n")

# Simple dataset
stations = ["A", "B", "C", "D", "E"]
station_indices = {s: i for i, s in enumerate(stations)}

edges = [
    ("A", "B"),
    ("A", "C"),
    ("B", "D"),
    ("C", "D"),
    ("D", "E")
]

# Creating graph
graph = AdjacencyListGraph(card_V=len(stations), directed=False)

# Adding edges
for u, v in edges:
    graph.insert_edge(station_indices[u], station_indices[v])

# User input
start_name = input("Enter START station (A–E): ").strip().upper()
goal_name = input("Enter DESTINATION station (A–E): ").strip().upper()

if start_name not in stations or goal_name not in stations:
    print(" Invalid station. Choose from A, B, C, D, or E.")
else:
    start = station_indices[start_name]
    goal = station_indices[goal_name]

    print("\n Running BFS...\n")
    result = bfs(graph, start)
    print(f" BFS returned type: {type(result)}")
    print(f" BFS raw output: {result}\n")

    if isinstance(result, tuple) and len(result) >= 2:
        color, parent = result[0], result[1]
    else:
        print(" Unexpected BFS output format.")
        sys.exit()

    # Reconstructs path using the parent list
    path = []
    current = goal
    visited = set()
    while current is not None and current not in visited:
        visited.add(current)
        path.insert(0, current)
        current = parent[current] if parent[current] is not None else None

    # Print result
    if path and path[0] == start:
        station_path = [stations[i] for i in path]
        print("\n Fewest Stops Path Found:")
        print(" → ".join(station_path))
        print(f"Total Stops: {len(station_path) - 1}")
    else:
        print("\n No route found between these stations.")