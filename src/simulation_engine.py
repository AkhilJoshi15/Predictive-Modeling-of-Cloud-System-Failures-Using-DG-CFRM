"""
Stub for counterfactual simulation engine.
Would run interventions on the dependency graph and propagate effects.
"""

def run_counterfactual_simulation(graph, telemetry, intervention):
    """
    graph: networkx graph
    telemetry: dict from collect_telemetry()
    intervention: dict describing an intervention, e.g. {"node": "serviceA", "impact": {"cpu": +0.2}}
    Returns simulated telemetry dict (dummy modified copy)
    """
    simulated = {k: v.copy() for k, v in telemetry.items()}
    node = intervention.get("node")
    impact = intervention.get("impact", {})
    if node in simulated:
        for k, delta in impact.items():
            simulated[node][k] = simulated[node].get(k, 0) + delta
    return simulated
