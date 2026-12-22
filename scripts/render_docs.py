#!/usr/bin/env python3
"""Check that README and knowledge notes exist and are non-empty."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
required = [root/"README.md", root/"knowledge"/"README.md"]
missing = [str(p) for p in required if not p.exists() or p.stat().st_size == 0]
if "--check" in sys.argv:
    print("FAIL missing: " + ", ".join(missing) if missing else "PASS docs present")
    raise SystemExit(1 if missing else 0)
print("Run with --check")
