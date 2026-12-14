# EvalGuard AI — Response Evaluation

EvalGuard AI — Response Evaluation explores a practical release question: did a change break behavior that matters? This local prototype checks saved responses against required and forbidden text, records per-case evidence, and blocks a release when the pass rate falls below a threshold.

> **Status: live prototype.** The [EvalGuard AI — Response Evaluation demo](https://evalops-seven.vercel.app/) runs predefined cases. Its checks are deterministic text matches; they do not establish factual accuracy, groundedness, safety, or overall model quality. No model is called.

## Try the demonstration

Python 3.10 or newer is required; there are no external dependencies.

The evaluation logic lives in `evaluation/engine.py`, while `evaluation/cli.py` handles command-line input and exit status. `evaluator.py` preserves the existing import and command entry point; `api/evaluate.py` serves the predefined web cases. Tests cover the CLI, local HTTP server and serverless handler.

```powershell
python app.py
```

Open http://127.0.0.1:8002. Run the baseline, then run the deliberately changed regression and compare the gate decisions.

The same two predefined cases are available through a Vercel Python function in `api/evaluate.py`. The deployed frontend and both backend cases were checked on 13 December 2026. It accepts no user-supplied prompts or target URLs, has no persistent state, and should not be treated as a production service.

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

This is not yet a full LLM evaluation platform. It has no model integration, authentication, durable experiment registry, semantic or RAG metrics, human review, observability, or production controls. A passing text check can miss harmful or incorrect responses. The local server listens only on localhost. The limited predefined-case Vercel handler is separate from the local server and has not been independently reviewed for public abuse controls.

<!-- ecosystem-links:start -->
## Explore the ecosystem

[Live portfolio](https://enterprise-ai-portfolio.vercel.app/) · [GitHub profile](https://github.com/harshalDharpure)

The portfolio is live. Individual project repositories may be prototypes or plans; consult each README for its actual status.

### Projects

- [BankFlow AI — Banking Workflow Assistant](https://github.com/harshalDharpure/bankos-ai)
- [CreditRisk AI — Lending Risk Explorer](https://github.com/harshalDharpure/creditmind)
- [FraudWatch AI — Transaction Monitoring](https://github.com/harshalDharpure/fraudgraph)
- [DocuExtract AI — Document Field Extraction](https://github.com/harshalDharpure/docutrust)
- [BankAssist AI — Banking FAQ & Support](https://github.com/harshalDharpure/omnibank)
- [BankConnect AI — Transfer Recovery Simulator](https://github.com/harshalDharpure/corebank-nexus)
- [ModelRoute AI — Inference Routing Simulator](https://github.com/harshalDharpure/inferos)
- [ModelTrain AI — Model Training Playground](https://github.com/harshalDharpure/modelforge)
- [EvalGuard AI — Response Evaluation](https://github.com/harshalDharpure/evalops)
- [PromptShield AI — AI Security Checks](https://github.com/harshalDharpure/sentinel-ai)
- [DeployGuard AI — Release Security Checks](https://github.com/harshalDharpure/secureship-ai)
- [QualityGate AI — Release Readiness](https://github.com/harshalDharpure/qualitygrid)
- [FallWatch AI — Wearable Impact Research](https://github.com/harshalDharpure/healthguard-ai)
- [FactoryMonitor AI — Equipment Alert Simulator](https://github.com/harshalDharpure/factorybrain)
- [WorkplaceSearch AI — Document Search](https://github.com/harshalDharpure/enterprisemind)

### Shared repositories

- [Portfolio site source](https://github.com/harshalDharpure/enterprise-ai-portfolio)
- [Shared infrastructure](https://github.com/harshalDharpure/enterprise-ai-infrastructure)
- [Shared SDK](https://github.com/harshalDharpure/enterprise-ai-shared-sdk)
- [GitOps](https://github.com/harshalDharpure/enterprise-ai-gitops)
- [Documentation](https://github.com/harshalDharpure/enterprise-ai-docs)

<!-- ecosystem-links:end -->
