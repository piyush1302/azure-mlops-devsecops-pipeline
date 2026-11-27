import argparse
import json
from pathlib import Path


def train_baseline_model(output_path: Path) -> dict:
    """Simulate deterministic model training and emit evaluation metrics."""
    metrics = {
        "model_version": "1.2.0",
        "accuracy": 0.924,
        "f1_score": 0.911,
        "latency_p95_ms": 28.4,
    }
    output_path.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    return metrics


def main() -> None:
    parser = argparse.ArgumentParser(description="Train MLOps baseline model")
    parser.add_argument("--output", default="model_metrics.json")
    args = parser.parse_args()
    metrics = train_baseline_model(Path(args.output))
    print(json.dumps(metrics, indent=2))


if __name__ == "__main__":
    main()
