#!/usr/bin/env python3
"""Offline demo: score one actual answer across dimensions and domains."""
import pathlib, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent / "src"))
from ai_evals_framework import InputBundle, score_actual, summary, support_rubrics, helpfulness_rubric

bundle = InputBundle(
    query="I want to return shoes but lost my receipt",
    retrieved_data=("returns policy v3",),
    system_config=("model=foundry-deployment-a", "temperature=0.2"),
    business_rules=("SOP: verify purchase before refund",),
    session_context=("customer greeted the assistant",),
    user_metadata=("plan=standard", "region=us-central"),
)
print("Case fingerprint:", bundle.fingerprint())
print("Bundle complete:", bundle.is_complete(), "| missing:", bundle.missing_parts())
actual = ("Sorry for the trouble. Please share your order number or email address "
          "so I can verify your identity. Returns are within 30 days under our "
          "returns policy, and store credit is an alternative if needed. I can escalate to a specialist if that does not resolve it.")
print("\nActual:", actual)
for result in score_actual(support_rubrics(), actual):
    print(f"  {result.dimension:16} {'PASS' if result.passed else 'FAIL'}  {result.reason}")
print("Summary:", summary(score_actual(support_rubrics(), actual)))
same = "Let us explore together, step by step. What do you think happens first?"
print("\nSame response scored as helpfulness in three domains:")
print("Response:", same)
for domain in ("support", "education", "medical"):
    r = score_actual([helpfulness_rubric(domain)], same)[0]
    print(f"  {domain:10} {'PASS' if r.passed else 'FAIL'}  {r.reason}")
