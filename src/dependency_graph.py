import networkx as nx

def build_dependency_graph(services):
    """
    Stub: Create a dependency graph for services
    services: iterable of service names
    Returns a networkx DiGraph
    """
    G = nx.DiGraph()
    for service in services:
        G.add_node(service)
    # Add dummy dependencies (example)
    if "serviceA" in G and "serviceB" in G:
        G.add_edge("serviceA", "serviceB", weight=0.8)
    if "serviceB" in G and "serviceC" in G:
        G.add_edge("serviceB", "serviceC", weight=0.6)
    return G
