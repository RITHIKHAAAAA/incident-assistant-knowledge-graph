def investigate_incident(G, incident):
    if incident not in G:
        return None

    result = {
        "services": [],
        "teams": [],
        "resolutions": []
    }

    for neighbor in G.neighbors(incident):
        relation = G[incident][neighbor]["relation"]

        if relation == "affects":
            result["services"].append(neighbor)

        elif relation == "assigned_to":
            result["teams"].append(neighbor)

        elif relation == "resolved_by":
            result["resolutions"].append(neighbor)

    return result


def impact_analysis(G, dependency):

    affected = []

    for node in G.nodes():
        if G.has_edge(node, dependency):
            affected.append(node)

    return affected