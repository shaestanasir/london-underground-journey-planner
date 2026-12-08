import networkx as nx
import random
import time
import matplotlib.pyplot as plt

# Generating a random tube network
def generate_tube_network(n, connection_factor=3):
    """
    Generates a random weighted undirected graph with n stations.
    Each station connects to around `connection_factor` random others.
    """
    G = nx.Graph()
    stations = [f"Station_{i}" for i in range(n)]
    G.add_nodes_from(stations)

    for i in range(n):
        num_connections = random.randint(1, connection_factor)
        connections = random.sample(stations, num_connections)
        for j in connections:
            if i != stations.index(j):
                weight = random.randint(1, 15)  # Journey duration (1–15 mins)
                G.add_edge(stations[i], j, weight=weight)
    return G


# this measures average shortest path computation time
def measure_avg_dijkstra_time(G, num_pairs=100):
    nodes = list(G.nodes)
    times = []

    for _ in range(num_pairs):
        src, dst = random.sample(nodes, 2)
        start_time = time.perf_counter()
        try:
            nx.single_source_dijkstra(G, src, dst)
        except nx.NetworkXNoPath:
            continue  # can skip if no path exists
        end_time = time.perf_counter()
        times.append(end_time - start_time)

    return sum(times) / len(times) if times else 0


# Running experiment for multiple graph sizes
def run_experiment():
    network_sizes = [100, 200, 400, 600, 800, 1000]
    avg_times = []

    print("Running empirical timing experiment...\n")

    for n in network_sizes:
        G = generate_tube_network(n)
        avg_time = measure_avg_dijkstra_time(G, num_pairs=50)
        avg_times.append(avg_time)
        print(f"n={n:4d} | Average shortest-path time: {avg_time:.6f} seconds")

    # Plot results
    plt.plot(network_sizes, avg_times, marker='o')
    plt.title("Empirical Dijkstra Performance")
    plt.xlabel("Number of Stations (n)")
    plt.ylabel("Average Time per Shortest Path (seconds)")
    plt.grid(True)
    plt.show()


#  MAIN EXECUTION
if __name__ == "__main__":
    run_experiment()
