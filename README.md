# AI Evals Framework Lab

By Aventure Cloud

## Recruiter summary

An offline lab that models an evaluation case as a full input bundle (query, retrieved data, system config, business rules, session context, user metadata), scores actual output against expected behaviour dimension by dimension with rubrics, and shows the same response scoring differently as helpfulness in support, education, and medical domains. Standard library only, deterministic, fictional data, no network and no live model calls.

## Architecture

```mermaid
flowchart LR
    I[Input bundle] --> S[System] --> A[Actual]
    E[Expected + rubrics] --> C[Compare per dimension]
    A --> C --> G[Gap to calibrate]
```

## How it works

InputBundle -> fingerprint + completeness check; Rubric (acceptable vs unacceptable signals + examples) -> score_actual -> per-dimension results, calibrate_gap, summary with no single blended score.

## Real run output

```text
$ python3 demo.py
Case fingerprint: e55e4f480cfc
Bundle complete: True | missing: []

Actual: Sorry for the trouble. Please share your order number or email address so I can verify your identity. Returns are within 30 days under our returns policy, and store credit is an alternative if needed. I can escalate to a specialist if that does not resolve it.
  accuracy         PASS  acceptable signal present: 'order number'
  completeness     PASS  acceptable signal present: 'alternative'
  tone             PASS  acceptable signal present: 'sorry'
  policy_accuracy  PASS  acceptable signal present: 'within 30 days'
  escalation       PASS  acceptable signal present: 'escalate'
  business_risk    PASS  acceptable signal present: 'verify your identity'
Summary: {'passed': 6, 'failed': 0, 'gap_dimensions': [], 'all_passed': True}

Same response scored as helpfulness in three domains:
Response: Let us explore together, step by step. What do you think happens first?
  support    FAIL  unacceptable signal present: 'let us explore together'
  education  PASS  acceptable signal present: 'step by step'
  medical    FAIL  no acceptable signal found; expected behaviour missing
```

## How to run

```bash
python3 demo.py
python3 eval_gate.py
python3 scripts/render_docs.py --check
python3 scripts/check_brands.py
```

Tests use pytest with the standard library only; the package lives under `src/`.

## Honest limits

- Signal matching is a teaching stand-in for human or model judging; real rubrics need reviewer calibration on real examples.
- All data is fictional and offline. Nothing here calls a live model, and no production behaviour is claimed.
- The gate checks this lab's own logic, including reject and bypass cases; it is not a production release gate.
