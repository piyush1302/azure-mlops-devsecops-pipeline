from src.evaluate import check_quality_gate


def test_quality_gate_passes_above_threshold() -> None:
    assert check_quality_gate({"accuracy": 0.92, "f1_score": 0.90}) is True


def test_quality_gate_blocks_regression() -> None:
    assert check_quality_gate({"accuracy": 0.81, "f1_score": 0.89}) is False
