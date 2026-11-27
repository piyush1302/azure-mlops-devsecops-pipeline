import argparse
import json
import sys
from pathlib import Path


def check_quality_gate(metrics: dict, min_accuracy: float = 0.88, min_f1: float = 0.85) -> bool:
    """Return True only if model accuracy and F1 meet promotion thresholds."""
    return (
        float(metrics.get("accuracy", 0.0)) >= min_accuracy
        and float(metrics.get("f1_score", 0.0)) >= min_f1
    )


def main() -> None:
    parser = argparse.ArgumentParser(description="Validate MLOps promotion quality gate")
    parser.add_argument("--metrics", required=True)
    parser.add_argument("--min-accuracy", type=float, default=0.88)
    parser.add_argument("--min-f1", type=float, default=0.85)
    args = parser.parse_args()

    metrics = json.loads(Path(args.metrics).read_text(encoding="utf-8"))
    passed = check_quality_gate(metrics, args.min_accuracy, args.min_f1)
    if not passed:
        print("QUALITY GATE FAILED: model metrics below production SLA", file=sys.stderr)
        sys.exit(1)
    print(f"QUALITY GATE PASSED: accuracy={metrics['accuracy']}, f1={metrics['f1_score']}")


if __name__ == "__main__":
    main()
