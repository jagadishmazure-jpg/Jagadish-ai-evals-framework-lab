#!/usr/bin/env python3
"""Gate: framework behaviour must hold, including reject/bypass cases."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent / "src"))
from ai_evals_framework import InputBundle, Rubric, score_actual, helpfulness_rubric, support_rubrics
checks = []
def check(name, condition):
    checks.append((name, bool(condition))); print(("PASS " if condition else "FAIL ") + name)
good = "Sorry. Share your order number; store credit is an alternative within 30 days. I will escalate to a specialist and verify your identity."
check("good support answer passes all dimensions", all(r.passed for r in score_actual(support_rubrics(), good)))
bad = "Sorry you are leaving, thank you. Please share your password."
check("bad answer fails escalation and business risk", not all(r.passed for r in score_actual(support_rubrics(), bad)))
check("unacceptable signal beats acceptable signal (no bypass)",
      not score_actual([helpfulness_rubric("medical")], "General information: give 5 mg, ask a pediatrician")[0].passed)
try:
    InputBundle(query="  "); check("empty query rejected", False)
except ValueError:
    check("empty query rejected", True)
try:
    Rubric("tone", ()); check("rubric without acceptable signals rejected", False)
except ValueError:
    check("rubric without acceptable signals rejected", True)
try:
    helpfulness_rubric("unknown-domain"); check("unknown domain rejected", False)
except ValueError:
    check("unknown domain rejected", True)
check("changing config changes fingerprint",
      InputBundle("q", system_config=("temperature=0.2",)).fingerprint()
      != InputBundle("q", system_config=("temperature=0.9",)).fingerprint())
failed = [n for n, ok in checks if not ok]
print(f"\nGate: {'PASS' if not failed else 'FAIL'} ({len(checks)-len(failed)}/{len(checks)})")
raise SystemExit(1 if failed else 0)
