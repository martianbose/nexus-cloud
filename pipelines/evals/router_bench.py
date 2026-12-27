import json
import statistics
import time

def route_request(complexity_score: float, budget_ms: float = 25.0):
    t0 = time.perf_counter()
    if complexity_score < 0.6:
        tier, cost_per_1k, sim_sleep = "fast-small", 0.15, 0.002
    else:
        tier, cost_per_1k, sim_sleep = "strong-fallback", 1.80, 0.006
    time.sleep(sim_sleep)
    elapsed_ms = (time.perf_counter() - t0) * 1000.0
    if elapsed_ms > budget_ms:
        tier = "budget-degraded"
    return tier, cost_per_1k, elapsed_ms

def run_bench(n: int = 40):
    latencies = []
    tiers = {}
    total_cost = 0.0
    for i in range(n):
        score = (i % 5) / 5.0
        tier, cost_1k, ms = route_request(score)
        latencies.append(ms)
        tiers[tier] = tiers.get(tier, 0) + 1
        total_cost += cost_1k / 1000.0
    latencies.sort()
    p50 = statistics.median(latencies)
    p95 = latencies[int(0.95 * (len(latencies) - 1))]
    print(json.dumps({
        "requests": n,
        "p50_ms": round(p50, 2),
        "p95_ms": round(p95, 2),
        "est_cost_usd": round(total_cost, 6),
        "tiers": tiers,
    }))

if __name__ == "__main__":
    run_bench()
