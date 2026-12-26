# Nexus Cloud Architecture

```mermaid
flowchart LR
    Client --> Gateway --> IAM
    Gateway --> SearchQuery
    Gateway --> BlobStorage --> Queue --> SearchIndexer --> KVStore
    Gateway --> ComputeSim
    ChaosController -.-> Gateway & KVStore & ComputeSim
```

```mermaid
flowchart TB
    subgraph AI["1. Artificial Intelligence"]
        subgraph ML["2. Machine Learning"]
            subgraph NN["3. Neural Networks"]
                subgraph DL["4. Deep Learning"]
                    subgraph GenAI["5. Generative AI"]
                        LLM["6. Large Language Models"]
                    end
                end
            end
        end
    end
```
