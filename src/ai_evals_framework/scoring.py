"""Score actual output against expected behaviour, dimension by dimension."""
from .models import DimensionResult

def score_one(rubric, actual_text):
    text = (actual_text or "").lower()
    for signal in rubric.unacceptable_signals:
        if signal.lower() in text:
            return DimensionResult(rubric.dimension, False, f"unacceptable signal present: {signal!r}")
    for signal in rubric.acceptable_signals:
        if signal.lower() in text:
            return DimensionResult(rubric.dimension, True, f"acceptable signal present: {signal!r}")
    return DimensionResult(rubric.dimension, False, "no acceptable signal found; expected behaviour missing")

def score_actual(rubrics, actual_text):
    """One result per dimension. Deliberately no single blended score."""
    if not rubrics:
        raise ValueError("at least one rubric is required")
    return [score_one(r, actual_text) for r in rubrics]

def calibrate_gap(results):
    return [r.dimension for r in results if not r.passed]

def summary(results):
    passed = sum(1 for r in results if r.passed)
    return {"passed": passed, "failed": len(results) - passed,
            "gap_dimensions": calibrate_gap(results),
            "all_passed": passed == len(results) and bool(results)}
