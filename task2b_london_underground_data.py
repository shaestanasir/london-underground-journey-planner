import pandas as pd
import networkx as nx

# Loading Excel
file_path = "London Underground Data.xlsx"
df = pd.read_excel(file_path, header=None)

# checks first few rows
print(df.head())

# If columns are: Line, Station1, Station2, Time
# we should assign them proper names
df.columns = ['Line', 'Station1', 'Station2', 'Time']

# Building graph
G = nx.Graph()

for _, row in df.iterrows():
    station1 = row['Station1']
    station2 = row['Station2']
    time = row['Time']

    # this skips rows with missing data
    if pd.isna(station1) or pd.isna(station2) or pd.isna(time):
        continue

    # if there are multiple connections, then keep the minimum time
    if G.has_edge(station1, station2):
        existing_time = G[station1][station2]['weight']
        if time < existing_time:
            G[station1][station2]['weight'] = time
    else:
        G.add_edge(station1, station2, weight=time)

print(f"\nGraph built successfully with {len(G.nodes)} stations and {len(G.edges)} connections.")
print("Sample connections:")
for u, v, data in list(G.edges(data=True))[:10]:
    print(f"{u} <--> {v} : {data['weight']} min")


#Testing Section: Short and Long Journeys

import networkx as nx

# Example 1: Short journey (small number of stations)
source_1 = "Covent Garden"
target_1 = "Leicester Square"

try:
    path_1 = nx.shortest_path(G, source=source_1, target=target_1, weight="weight")
    length_1 = nx.shortest_path_length(G, source=source_1, target=target_1, weight="weight")
    print("\n=== Short Journey Test ===")
    print(f"From: {source_1}")
    print(f"To: {target_1}")
    print(f"Path: {' -> '.join(path_1)}")
    print(f"Total Journey Time: {length_1:.1f} minutes")
except nx.NetworkXNoPath:
    print(f"No path found between {source_1} and {target_1}.")


# Example 2: Long journey (spanning the network)
source_2 = "Wimbledon"
target_2 = "Stratford"

try:
    path_2 = nx.shortest_path(G, source=source_2, target=target_2, weight="weight")
    length_2 = nx.shortest_path_length(G, source=source_2, target=target_2, weight="weight")
    print("\n=== Long Journey Test ===")
    print(f"From: {source_2}")
    print(f"To: {target_2}")
    print(f"Path: {' -> '.join(path_2)}")
    print(f"Total Journey Time: {length_2:.1f} minutes")
except nx.NetworkXNoPath:
    print(f"No path found between {source_2} and {target_2}.")

