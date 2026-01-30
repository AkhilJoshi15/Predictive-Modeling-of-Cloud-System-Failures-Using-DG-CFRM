from src.telemetry_collector import collect_telemetry
from src.dependency_graph import build_dependency_graph
from src.simulation_engine import run_counterfactual_simulation
from src.risk_estimator import estimate_risk

def main():
    telemetry = collect_telemetry()
    services = telemetry.keys()
    G = build_dependency_graph(services)

    print("Telemetry (raw):")
    print(telemetry)

    print("\\nDummy dependency graph edges:")
    print(list(G.edges(data=True)))

    baseline_risks = estimate_risk(telemetry)
    print("\\nBaseline risk scores:")
    print(baseline_risks)

    intervention = {"node": "serviceA", "impact": {"cpu": 0.25, "latency_ms": 5}}
    simulated = run_counterfactual_simulation(G, telemetry, intervention)

    print("\\nSimulated telemetry after intervention on serviceA:")
    print(simulated)

    simulated_risks = estimate_risk(simulated)
    print("\\nSimulated risk scores:")
    print(simulated_risks)

if __name__ == '__main__':
    main()
