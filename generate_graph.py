import pandas as pd
from pyvis.network import Network

net = Network(height="700px", width="100%", directed=True)

services = pd.read_csv("services.csv")
incidents = pd.read_csv("incidents.csv")
resolutions = pd.read_csv("resolutions.csv")

def add_safe_node(node_name):
    
    name_str = str(node_name)
    
    if name_str not in net.get_nodes():
        net.add_node(name_str, label=name_str)

for _, row in services.iterrows():
    add_safe_node(row["service"])
    add_safe_node(row["depends_on"])
    add_safe_node(row["owned_by"])
    
    net.add_edge(str(row["service"]), str(row["depends_on"]), title="depends_on")
    net.add_edge(str(row["service"]), str(row["owned_by"]), title="owned_by")

for _, row in incidents.iterrows():
    add_safe_node(row["incident"])
    add_safe_node(row["service"])
    add_safe_node(row["assigned_team"])
    
    net.add_edge(str(row["incident"]), str(row["service"]), title="affects")
    net.add_edge(str(row["incident"]), str(row["assigned_team"]), title="assigned_to")

for _, row in resolutions.iterrows():
    add_safe_node(row["incident"])
    add_safe_node(row["resolution"])
    
    net.add_edge(str(row["incident"]), str(row["resolution"]), title="resolved_by")

net.toggle_physics(False)

net.save_graph("graph.html")
print("Graph generated successfully from CSV files!")