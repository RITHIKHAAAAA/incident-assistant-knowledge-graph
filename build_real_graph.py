import pandas as pd
import networkx as nx
from pyvis.network import Network

# Load dataset
df = pd.read_csv("incident_event_log.csv")

# Keep only first 500 incidents for now
df = df.head(500)

G = nx.DiGraph()

for _, row in df.iterrows():

    incident = str(row["number"])

    if pd.notna(row["category"]):
        G.add_edge(incident, str(row["category"]),
                   relation="belongs_to")

    if pd.notna(row["assignment_group"]):
        G.add_edge(incident, str(row["assignment_group"]),
                   relation="assigned_to_group")

    if pd.notna(row["priority"]):
        G.add_edge(incident, str(row["priority"]),
                   relation="has_priority")

    if pd.notna(row["incident_state"]):
        G.add_edge(incident, str(row["incident_state"]),
                   relation="has_state")

# Create visualization
net = Network(height="800px", width="100%", directed=True)

net.from_nx(G)

net.toggle_physics(False)

net.show("real_graph.html", notebook=False)

print("Graph generated successfully!")