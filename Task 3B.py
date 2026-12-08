import importlib.util
import sys
import os
import time
import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

# Setting up paths (reused from subtask 3A)
base_folder = os.path.dirname(__file__)
base_path = os.path.join(base_folder, "clrsPython")

# Adding all subfolders inside clrsPython to sys.path
for root, dirs, files in os.walk(base_path):
    if root not in sys.path:
        sys.path.append(root)

# Importing required CLRS Python modules
chapter20_path = os.path.join(base_path, "chapter 20", "bfs.py") # CLRS Chapter.20 - BFS
utility_path = os.path.join(base_path, "Utility functions", "adjacency_list_graph.py") #CLRS Utility functions
random_graph_path = os.path.join(base_path, "Utility functions", "generate_random_graph.py") #CLRS Utility functions
print_path_path = os.path.join(base_path, "chapter 20", "print_path.py") # CLRS Chapter.20 - print_path

# Loading adjacency_list_graph(Utility function)
spec_graph = importlib.util.spec_from_file_location("adjacency_list_graph", utility_path)
graph_module = importlib.util.module_from_spec(spec_graph)
sys.modules["adjacency_list_graph"] = graph_module
spec_graph.loader.exec_module(graph_module)

# Loading bfs(Chapter.20)
spec_bfs = importlib.util.spec_from_file_location("bfs", chapter20_path)
bfs_module = importlib.util.module_from_spec(spec_bfs)
sys.modules["bfs"] = bfs_module
spec_bfs.loader.exec_module(bfs_module)

# Loading generate_random_graph(Utility function)
spec_gen = importlib.util.spec_from_file_location("generate_random_graph", random_graph_path)
gen_module = importlib.util.module_from_spec(spec_gen)
sys.modules["generate_random_graph"] = gen_module
spec_gen.loader.exec_module(gen_module)

# Loading print_path(Chapter.20)
spec_print = importlib.util.spec_from_file_location("print_path", print_path_path)
print_module = importlib.util.module_from_spec(spec_print)
sys.modules["print_path"] = print_module
spec_print.loader.exec_module(print_module)

# Assigning libraries from CLRS respectively
AdjacencyListGraph = graph_module.AdjacencyListGraph
bfs = bfs_module.bfs
generate_random_graph = gen_module.generate_random_graph
print_path = print_module.print_path


# Helper functions
# Reused from Task 3A (To makes the CLRS output easier)
def reconstruct_path(start, goal, parent, dist, station_names):
    """Builds the path using CLRS print_path and returns station names"""
    if dist[goal] == float('inf'): #Unreachable destination
        return None, float('inf')

    # Using print_path() to reconstruct station order(It returns list of vertex indices forming the route)
    path = print_path(parent, start, goal, lambda i: i)
    if path is None:
        return None, float('inf')

    # Convert indices to real station names
    if station_names:
        station_path = [station_names[i] for i in path]
    else:
        station_path = path

    stops = len(station_path) - 1
    return station_path, stops


# Empirical Performance Measurement
print("\n=== Task 3(b): Empirical Performance Measurement ===\n")

ns = list(range(100, 1100, 100)) # Graph sizes from 100 to 1000
avgs = []
num_pairs = 100  # Number of random pairs per n

for n in ns:
    # CLRS generate_random_graphs
    graph = generate_random_graph(card_V=n, edge_probability=0.05, by_adjacency_lists=True, directed=False)
    times = []

    for _ in range(num_pairs):
        start = np.random.randint(0, n)
        goal = np.random.randint(0, n)
        while goal == start:  #Ensures two distinct vertices
            goal = np.random.randint(0, n)

        # Measures BFS execution time
        t0 = time.time()
        result = bfs(graph, start)
        t1 = time.time()

        # CLRS bfs return (dist, parent) tuple
        if isinstance(result, tuple) and len(result) == 2:
            dist, parent = result
        else:
            print("Unexpected BFS output format.")
            continue

        times.append(t1 - t0)

    # Average BFS runtime for current graph size
    avg_time = np.mean(times)
    avgs.append(avg_time)
    print(f"n = {n}, Average time: {avg_time:.6f} seconds")

# Plotting results
plt.plot(ns, avgs, marker='o')
plt.xlabel('Network Size (n)')
plt.ylabel('Average Time per Calculation (seconds)')
plt.title('Average Time vs Network Size')
plt.grid(True)
plt.show()


# Application with London Underground Data
print("\n=== Task 3(b): Application with London Underground Data ===\n")

# Loading the Excel sheet
df = pd.read_excel("London Underground data.xlsx", header=None)

# Collecting stations and valid connections
stations = set()
edges = set()

for row in df.itertuples(index=False):
    line = row[0]
    stat1 = row[1].strip() if isinstance(row[1], str) else None
    stat2 = row[2].strip() if isinstance(row[2], str) else None
    time_val = row[3] if len(row) > 3 else None

    if stat1:
        stations.add(stat1)
    if stat2:
        stations.add(stat2)

    # Adding edge only if connections have valid time data
    if stat2 and pd.notna(time_val):
        edge = tuple(sorted([stat1, stat2]))
        edges.add(edge)

# Assign station indices (Reused from Task 3A)
station_list = sorted(list(stations))
station_indices = {s: i for i, s in enumerate(station_list)}
num_stations = len(station_list)

# Building graph using CLRS adjacency_list_graph
graph = AdjacencyListGraph(num_stations, directed=False)

# Inserting edges into graph to avoid duplicates
for stat1, stat2 in edges:
    u = station_indices[stat1]
    v = station_indices[stat2]
    if not graph.has_edge(u, v): # checks existing edge
        graph.insert_edge(u, v)  # adds edge between vertices

# Finding Fewest Stops Path
def find_fewest_stops(start_name, goal_name):
    start_name = start_name.strip()
    goal_name = goal_name.strip()

    if start_name not in station_indices or goal_name not in station_indices:
        print(f"Invalid station: {start_name} or {goal_name}")
        return

    start = station_indices[start_name]
    goal = station_indices[goal_name]

    result = bfs(graph, start)

    if isinstance(result, tuple) and len(result) == 2:
        dist, parent = result
    else:
        print("Unexpected BFS output format.")
        return

    # Produces route outputs(reused from task 3A)
    path, stops = reconstruct_path(start, goal, parent, dist, station_list)

    if path is not None:
        print(f"Fewest Stops Path from {start_name} to {goal_name}:")
        print(" → ".join(path))
        print(f"Total Stops: {stops}\n")
    else:
        print(f"No route found from {start_name} to {goal_name}.\n")


# Test Cases
find_fewest_stops("Notting Hill Gate", "Oxford Circus")
find_fewest_stops("Covent Garden", "Leicester Square")
find_fewest_stops("Wimbledon", "Stratford")
