import pandas as pd
import networkx as nx

# Create graph
G = nx.DiGraph()

# Load CSVs
services = pd.read_csv("services.csv")
incidents = pd.read_csv("incidents.csv")
resolutions = pd.read_csv("resolutions.csv")

# Services -> Dependencies -> Teams
for _, row in services.iterrows():
    G.add_edge(row["service"], row["depends_on"], relation="depends_on")
    G.add_edge(row["service"], row["owned_by"], relation="owned_by")

# Incidents -> Services -> Teams
for _, row in incidents.iterrows():
    G.add_edge(row["incident"], row["service"], relation="affects")
    G.add_edge(row["incident"], row["assigned_team"], relation="assigned_to")

# Incidents -> Resolutions
for _, row in resolutions.iterrows():
    G.add_edge(row["incident"], row["resolution"], relation="resolved_by")

print("Nodes:", G.number_of_nodes())
print("Edges:", G.number_of_edges())

print("\n--- Database Timeout Investigation ---")

incident = "Database Timeout"

if incident in G:
    print("Connected information:")

    for neighbor in G.neighbors(incident):
        relation = G[incident][neighbor]["relation"]
        print(f"{relation} -> {neighbor}")

print("\n--- PostgreSQL Impact Analysis ---")

dependency = "PostgreSQL"

affected = []

for node in G.nodes():
    if G.has_edge(node, dependency):
        affected.append(node)

for service in affected:
    print(service)        