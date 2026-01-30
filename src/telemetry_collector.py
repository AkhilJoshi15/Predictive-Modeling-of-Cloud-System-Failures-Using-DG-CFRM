"""
Stub telemetry collector for DG-CFRM.
In a real project this would collect telemetry from cloud APIs / metrics stores.
"""

def collect_telemetry():
    """
    Stub: Would collect telemetry from cloud services.
    Returns dummy dictionary for demo purposes.
    """
    return {
        "serviceA": {"cpu": 0.5, "mem": 0.3, "latency_ms": 12},
        "serviceB": {"cpu": 0.1, "mem": 0.2, "latency_ms": 8},
        "serviceC": {"cpu": 0.7, "mem": 0.6, "latency_ms": 30},
    }
