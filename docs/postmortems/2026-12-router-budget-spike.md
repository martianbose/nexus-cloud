# Postmortem: Latency Budget Breach Under High-Complexity Mix

- **What broke:** Elevated `complexity_score` traffic pushed requests onto `strong-fallback`.
- **How tests caught it:** `tests/test_router_bench.py` locks tier selection and cost ordering.
- **Invariant added:** Explicit `budget_ms` downgrade to `budget-degraded`.
