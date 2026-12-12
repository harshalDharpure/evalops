# EvalOps

EvalOps explores a practical release question: did a change break behavior that matters? This local prototype checks saved responses against required and forbidden text, records per-case evidence, and blocks a release when the pass rate falls below a threshold.

> **Status: local prototype.** The checks are deterministic text matches. They do not establish factual accuracy, groundedness, safety, or overall model quality. No model is called and no live service is deployed.

## Try the demonstration

Python 3.10 or newer is required; there are no external dependencies.

```powershell
python app.py
```

Open http://127.0.0.1:8002. Run the baseline, then run the deliberately changed regression and compare the gate decisions.

For a command-line release gate:

```powershell
python evaluator.py examples/baseline.json
python evaluator.py examples/regression.json
python -m unittest -v
```

The evaluator exits with code 0 when the pass-rate gate succeeds and 1 when it fails. Use `--threshold 0.95` to change the threshold. Each case must contain at least one required or forbidden string. Matching ignores letter case. The report contains a SHA-256 hash of the canonical dataset, case-level failures, and the gate decision. Inputs and outputs in the examples are fictional.

```mermaid
flowchart LR
    A[Versioned response dataset] --> B[Deterministic checks]
    B --> C[Case-level evidence]
    C --> D{Pass-rate threshold}
    D -->|Pass| E[Gate passes]
    D -->|Fail| F[Gate blocks]
```

## What is missing

This is not yet a full LLM evaluation platform. It has no model integration, authentication, durable experiment registry, semantic or RAG metrics, human review, observability, or production deployment. A passing text check can miss harmful or incorrect responses. The server listens only on localhost and must not be exposed publicly.
