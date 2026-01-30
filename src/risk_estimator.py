"""
Stub for probabilistic risk scoring.
Given telemetry (real or simulated) produce a simple risk score per service.
"""

def estimate_risk(telemetry):
    """
    telemetry: dict of service -> metrics
    Returns dict of service -> risk_score (0.0 low - 1.0 high)
    """
    risks = {}
    for svc, metrics in telemetry.items():
        cpu = metrics.get("cpu", 0.0)
        mem = metrics.get("mem", 0.0)
        latency = metrics.get("latency_ms", 0.0)
        score = min(1.0, 0.5 * cpu + 0.3 * mem + 0.002 * latency)
        risks[svc] = round(score, 3)
    return risks
