# Nexus Cloud

Modular holding-company and cloud platform prototype inspired by Alphabet/Google—combining IAM/metering, search indexing & ranking, sharded KV/blob storage, compute scheduling, data-center chaos simulation, and a 6-layer AI stack.

## Docs

- [System Architecture Diagram](./docs/architecture.md)
- [Architecture & Diagrams](./docs/architecture.md)
- [AI Hierarchy Layers](./docs/ai-layers.md)
- [MIT License](./LICENSE)

## AI Hierarchy Layers (Outer to Inner)

1. Artificial Intelligence (`packages/ai-governance`)
2. Machine Learning (`services/trainer-sim`, `pipelines/evals`)
3. Neural Networks (`services/embedder-worker`)
4. Deep Learning (`services/vector-index`, `packages/model-registry`)
5. Generative AI (`services/inference-gateway`)
6. Large Language Models (`services/inference-gateway/models/llm`)

## Quickstart (v0.1 Slice)

```bash
python3 -m unittest discover -s tests -v
```
