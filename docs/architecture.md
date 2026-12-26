# Nexus Cloud System Architecture

```mermaid
flowchart TB
    Client["Client / nexusctl CLI / Cloud Console"]
    subgraph Edge["Control Plane & Edge"]
        GW["API Gateway"]
        IAM["IAM & Quota Ledger"]
        TEL["Telemetry"]
    end
    subgraph AIStack["6-Layer AI Stack"]
        GOV["1. AI Governance"]
        TRN["2. ML Trainer & Evals"]
        EMB["3. Neural Embedder"]
        VEC["4. DL Vector Index & Registry"]
        INF["5. GenAI & 6. LLM Serving"]
    end
    subgraph DataSearch["Storage & Search"]
        BLOB["Blob Storage"]
        KV["Sharded KV / DB"]
        IDX["Search Indexer"]
        QRY["Search Query"]
    end
    subgraph DCSim["Data Center Sim"]
        COMP["Compute Sim"]
        CHAOS["Chaos Controller"]
    end
    Q[("Queue")]
    Client --> GW --> IAM
    GW --> QRY & INF & BLOB & KV & COMP
    BLOB --> Q --> IDX & EMB
    IDX --> KV
    EMB --> VEC
    QRY --> KV & VEC
    GOV --> INF
    TRN --> VEC & BLOB
    INF --> IAM
    COMP --> KV & TRN
    CHAOS -.-> GW & KV & COMP & INF
    GW & IDX & EMB & INF & COMP -.-> TEL
```
