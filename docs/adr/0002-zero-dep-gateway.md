# ADR-0002: Dependency-Free Gateway Slice & Budgeted Routing

- **Status:** Accepted
- **Artifact:** `services/gateway/app.py`, `pipelines/evals/router_bench.py`, `tests/test_gateway.py`
- **Decision:** Keep v0.1 auth/quota (`200`/`401`/`429`) and router benchmarks on Python stdlib before wiring external brokers.
