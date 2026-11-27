# Azure MLOps & DevSecOps Pipeline

End-to-end **MLOps CI/CD/CT reference architecture** on **Microsoft Azure, Azure DevOps YAML Pipelines, and AKS**, enforcing **reproducible training**, **automated model evaluation quality gates**, **GitLeaks & Trivy container hardening**, **manual UAT/Prod approvals**, and **zero-trust private AKS inference deployment**.

## MLOps & DevSecOps Lifecycle

```mermaid
flowchart LR
    Code["Git Trunk<br/>Train & Eval Code"] --> Lint["Lint & Unit Tests"]
    Lint --> Train["Reproducible Training<br/>& Metrics Capture"]
    Train --> Gate["Automated Quality Gate<br/>Accuracy / F1 >= Threshold"]
    Gate --> Sec["Docker Build &<br/>Trivy CVE Scan"]
    Sec --> ACR["Push Signed Image<br/>to Private ACR"]
    ACR --> Appr["UAT / Prod<br/>Approval Gate"]
    Appr --> AKS["Deploy Non-Root<br/>Inference on AKS"]
```

## Key Engineering Highlights

- **Automated Evaluation Gate:** Blocks model promotion in CI if validation accuracy or F1 falls below baseline SLA (`min_accuracy=0.88`).
- **DevSecOps Supply Chain:** Runs `gitleaks`, unit tests, non-root `Dockerfile`, and `trivy` HIGH/CRITICAL CVE gating before pushing to private ACR.
- **AKS Production Serving:** Non-root pod security context, readiness/liveness probes, CPU/Memory limits, HPA autoscaling, and internal load balancer / Private Endpoint routing.

## Quickstart

```bash
pip install -r requirements.txt
python src/train.py --output model_metrics.json
python src/evaluate.py --metrics model_metrics.json --min-accuracy 0.88
pytest -v
```
