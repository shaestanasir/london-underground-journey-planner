import networkx as nx
import random
import time
import matplotlib.pyplot as plt


# this function is to generate a random weighted tube network with n stations
def generate_tube_network(n):
    G = nx.Graph()
    # Adding stations
    for i in range(n):
        G.add_node(f"Station_{i}")

    # Adding random connections
    for i in range(n):
        # Each station connects to 2–5 random others
        for _ in range(random.randint(2, 5)):
            j = random.randint(0, n - 1)
            if i != j:
                # Random journey duration between 2 and 15 minutes
                duration = random.randint(2, 15)
                G.add_edge(f"Station_{i}", f"Station_{j}", weight=duration)

    return G


# Example: generating a small random network with 10 stations
if __name__ == "__main__":
    small_network = generate_tube_network(10)
    print(
        f"Generated network with {small_network.number_of_nodes()} stations and {small_network.number_of_edges()} connections.")
    print("Sample connections:")
    for u, v, data in list(small_network.edges(data=True))[:10]:
        print(f"{u} <--> {v} : {data['weight']} min")
