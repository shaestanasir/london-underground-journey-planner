#Empirical Measurement and Application

import time
import random
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
from adjacency_list_graph import AdjacencyListGraph
from mst import kruskal, get_total_weight


# Station class and Dijkstra function for impact analysis
class Station:
    def __init__(self, name):
        self.name = name
        self.key = float('inf')

    @staticmethod
    def get_key(station):
        return station.key

    @staticmethod
    def set_key(station, new_key):
        station.key = new_key

    def __str__(self):
        return self.name

    def __repr__(self):
        return self.name


def dijkstra_library(graph, source, dest):
    """Dijkstra's algorithm for shortest path finding."""
    stations = {}
    for node_name in graph:
        stations[node_name] = Station(node_name)

    dist = {node: float('inf') for node in graph}
    prev = {node: None for node in graph}
    dist[source] = 0
    stations[source].key = 0

    from min_heap_priority_queue import MinHeapPriorityQueue
    priority_queue = MinHeapPriorityQueue(get_key_func=Station.get_key,
                                          set_key_func=Station.set_key)

    for node in graph:
        priority_queue.insert(stations[node])

    while priority_queue.get_size() > 0:
        u_station = priority_queue.extract_min()
        u = u_station.name

        if u == dest:
            break

        for neighbor, weight in graph[u]:
            alt = dist[u] + weight
            if alt < dist[neighbor]:
                dist[neighbor] = alt
                prev[neighbor] = u
                stations[neighbor].key = alt
                priority_queue.decrease_key(stations[neighbor], alt)

    path = []
    current = dest
    while current is not None:
        path.append(current)
        current = prev[current]
    path.reverse()

    return path, dist[dest]


def load_london_underground_data(file_path='London Underground data.xlsx'):
    """Load London Underground data from Excel file with proper parsing."""
    try:
        df = pd.read_excel(file_path, engine='openpyxl')
        print(f"Loaded Excel file with {len(df)} rows")
        print("Columns:", df.columns.tolist())
        print("First few rows:")
        print(df.head())

        graph = {}

        # Process based on the actual column structure
        for _, row in df.iterrows():
            # The data appears to be: Line, Station1, Station2, Time
            line = str(row['Bakerloo']).strip()
            station1 = str(row['Harrow & Wealdstone']).strip()
            station2 = str(row['Unnamed: 2']).strip() if pd.notna(row['Unnamed: 2']) else None
            time_str = str(row['Unnamed: 3']).strip() if pd.notna(row['Unnamed: 3']) else None

            # Only process if we have both stations and a time
            if station1 and station2 and station1 != 'nan' and station2 != 'nan':
                # Convert time to float, handle text values
                try:
                    time_val = float(time_str) if time_str and time_str != 'nan' else 2.0
                except:
                    time_val = 2.0  # default if conversion fails

                # Adding to graph (undirected)
                if station1 not in graph:
                    graph[station1] = []
                if station2 not in graph:
                    graph[station2] = []

                graph[station1].append((station2, time_val))
                graph[station2].append((station1, time_val))

        # Simplify multiple connections
        simplified_graph = {}
        for station, connections in graph.items():
            min_times = {}
            for neighbor, time_val in connections:
                if neighbor not in min_times or time_val < min_times[neighbor]:
                    min_times[neighbor] = time_val

            simplified_graph[station] = [(neighbor, min_times[neighbor]) for neighbor in min_times]

        print(f"Successfully loaded network with {len(simplified_graph)} stations")
        return simplified_graph

    except Exception as e:
        print(f"Error loading London Underground data: {e}")
        return None


def create_sample_network():
    """Create a sample network if Excel file cannot be loaded."""
    return {
        'Baker Street': [('Regent\'s Park', 2), ('Marylebone', 3)],
        'Regent\'s Park': [('Baker Street', 2), ('Oxford Circus', 3)],
        'Oxford Circus': [('Regent\'s Park', 3), ('Piccadilly Circus', 2)],
        'Piccadilly Circus': [('Oxford Circus', 2), ('Leicester Square', 2)],
        'Leicester Square': [('Piccadilly Circus', 2), ('Covent Garden', 1)],
        'Covent Garden': [('Leicester Square', 1), ('Holborn', 2)],
        'Holborn': [('Covent Garden', 2)],  # Removed 'Chancery Lane' reference
        'Marylebone': [('Baker Street', 3), ('Edgware Road', 2)],
        'Edgware Road': [('Marylebone', 2), ('Paddington', 3)],
        'Paddington': [('Edgware Road', 3)]
    }


def generate_weighted_network(n, connection_probability=0.4, max_weight=20):
    """Generating artificial tube network with n stations and weighted connections."""
    vertices = [f"Station_{i}" for i in range(n)]
    edges = []

    for i in range(n):
        for j in range(i + 1, n):
            if random.random() < connection_probability:
                weight = random.randint(1, max_weight)
                edges.append((i, j, weight))

    return vertices, edges


def measure_mst_performance():
    """Measure empirical performance for MST computation across different network sizes."""
    network_sizes = [100, 200, 300, 400, 500]
    num_tests = 5
    results = []

    print("EMPIRICAL PERFORMANCE MEASUREMENT FOR MST COMPUTATION")
    print("Network Size    Avg Time (seconds)   Tests Successful")

    for n in network_sizes:
        total_time = 0
        successful_tests = 0

        for _ in range(num_tests):
            try:
                vertices, edges = generate_weighted_network(n)

                start_time = time.time()
                G = AdjacencyListGraph(len(vertices), False, True)
                for u, v, w in edges:
                    G.insert_edge(u, v, w)

                mst_graph = kruskal(G)
                end_time = time.time()

                total_time += (end_time - start_time)
                successful_tests += 1

            except Exception as e:
                continue

        if successful_tests > 0:
            avg_time = total_time / successful_tests
            results.append((n, avg_time))
            print(f"{n}             {avg_time:.6f}              {successful_tests}")
        else:
            print(f"{n}             No results              0")

    return results


def plot_mst_performance(results):
    """Plot MST performance results and compare with theoretical complexity."""
    sizes, times = zip(*results)

    plt.figure(figsize=(12, 5))

    plt.subplot(1, 2, 1)
    plt.plot(sizes, times, 'bo-', label='Empirical Performance', linewidth=2, markersize=6)

    theoretical = [size * np.log(size) * (times[0] / (sizes[0] * np.log(sizes[0])))
                   for size in sizes]
    plt.plot(sizes, theoretical, 'r--', label='Theoretical O(E log V)', linewidth=2)

    plt.xlabel('Network Size (Number of Stations)')
    plt.ylabel('Average Time (seconds)')
    plt.title('Empirical vs Theoretical Performance of Kruskal Algorithm')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.subplot(1, 2, 2)
    plt.loglog(sizes, times, 'bo-', label='Empirical Data', linewidth=2, markersize=6)
    plt.loglog(sizes, theoretical, 'r--', label='Theoretical O(E log V)', linewidth=2)

    plt.xlabel('Network Size (log scale)')
    plt.ylabel('Average Time (log scale)')
    plt.title('Performance on Log-Log Scale')
    plt.legend()
    plt.grid(True, alpha=0.3)

    plt.tight_layout()
    plt.savefig('mst_performance_analysis.png', dpi=300, bbox_inches='tight')
    plt.show()

    print("PERFORMANCE ANALYSIS SUMMARY")
    print("Theoretical Complexity: O(E log V) for Kruskal's algorithm")
    print("Empirical Growth Analysis:")
    for i in range(1, len(sizes)):
        size_ratio = sizes[i] / sizes[i - 1]
        time_ratio = times[i] / times[i - 1]
        print(f"  Size {sizes[i - 1]} to {sizes[i]}: Time increased {time_ratio:.2f}x")


def calculate_london_backbone(london_network):
    """Calculate core backbone of London Underground network using MST."""
    stations = list(london_network.keys())
    station_to_index = {station: idx for idx, station in enumerate(stations)}

    G = AdjacencyListGraph(len(stations), False, True)
    all_edges = []

    for station, connections in london_network.items():
        u = station_to_index[station]
        for neighbor, weight in connections:
            v = station_to_index[neighbor]
            if u < v:
                G.insert_edge(u, v, weight)
                all_edges.append((u, v, weight))

    mst_graph = kruskal(G)
    total_weight = get_total_weight(mst_graph)

    mst_edges = set()
    for u in range(mst_graph.get_card_V()):
        for edge in mst_graph.get_adj_list(u):
            v = edge.get_v()
            if u < v:
                mst_edges.add((u, v))

    redundant_edges = []
    for u, v, weight in all_edges:
        if (u, v) not in mst_edges and (v, u) not in mst_edges:
            redundant_edges.append((stations[u], stations[v], weight))

    return total_weight, mst_edges, redundant_edges, station_to_index


def analyze_impact(original_network, backbone_network, journey_start, journey_end, redundant_connections):
    """Analyze impact of redundant connection removal on journey planning."""
    print(f"IMPACT ANALYSIS: {journey_start} to {journey_end}")

    original_path, original_time = dijkstra_library(original_network, journey_start, journey_end)
    print(f"Original Path: {' -> '.join(original_path)}")
    print(f"Original Journey Time: {original_time:.1f} minutes")

    redundant_in_path = []
    for i in range(len(original_path) - 1):
        station_a, station_b = original_path[i], original_path[i + 1]
        connection_exists = any(
            (conn[0] == station_a and conn[1] == station_b) or
            (conn[0] == station_b and conn[1] == station_a)
            for conn in redundant_connections
        )
        if connection_exists:
            redundant_in_path.append((station_a, station_b))

    if redundant_in_path:
        print(f"Redundant connections in original path: {redundant_in_path}")

        backbone_path, backbone_time = dijkstra_library(backbone_network, journey_start, journey_end)
        print(f"Backbone Path: {' -> '.join(backbone_path)}")
        print(f"Backbone Journey Time: {backbone_time:.1f} minutes")

        time_difference = backbone_time - original_time
        print(f"Time Difference: +{time_difference:.1f} minutes on backbone")

        return original_path, original_time, backbone_path, backbone_time, redundant_in_path
    else:
        print("No redundant connections used in original path")
        return original_path, original_time, None, None, []


if __name__ == "__main__":
    print("TASK 4b: Empirical Measurement and Application")

    print("1. Empirical Performance measurement")
    performance_results = measure_mst_performance()
    plot_mst_performance(performance_results)

    print("2. London Underground Core Backbone Analysis")
    london_network = load_london_underground_data()

    if london_network is not None:
        total_weight, mst_edges, redundant_connections, station_map = calculate_london_backbone(london_network)

        print("Core Backbone Results:")
        print(f"Total MST Weight (Journey Time): {total_weight:.1f} minutes")
        print(f"Number of stations in backbone: {len(london_network)}")
        print(f"Number of redundant connections: {len(redundant_connections)}")

        print("Redundant Connections (first 10):")
        for i, (u, v, w) in enumerate(redundant_connections[:10]):
            print(f"  {i + 1}. {u} to {v} (Time: {w} min)")

        backbone_network = {}
        stations = list(london_network.keys())
        station_to_index = {station: idx for idx, station in enumerate(stations)}
        index_to_station = {idx: station for station, idx in station_to_index.items()}

        for u in range(len(stations)):
            backbone_network[stations[u]] = []

        for u, v in mst_edges:
            station_u = index_to_station[u]
            station_v = index_to_station[v]
            weight = None
            for neighbor, w in london_network[station_u]:
                if neighbor == station_v:
                    weight = w
                    break
            if weight is not None:
                backbone_network[station_u].append((station_v, weight))
                backbone_network[station_v].append((station_u, weight))

        print("3. Impact Analysis")
        available_stations = list(london_network.keys())
        if len(available_stations) >= 2:
            # Test with available stations
            test_start, test_end = available_stations[0], available_stations[-1]
            original_path, original_time, backbone_path, backbone_time, redundant_used = analyze_impact(
                london_network, backbone_network, test_start, test_end, redundant_connections
            )

            print("Impact Analysis Discussion:")
            if redundant_used:
                print("Redundant connections provide shortcuts and efficiency")
                print("Removing them increases journey time but maintains connectivity")
                print("Backbone ensures basic connectivity while redundant links optimize travel")
            else:
                print("Original path already uses optimal backbone connections")
                print("Redundant connections serve as alternatives, not optimizations")
                print("Network design ensures critical paths are in the core backbone")

    else:
        print("Could not load London Underground data for backbone analysis")