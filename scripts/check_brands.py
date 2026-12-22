#!/usr/bin/env python3
"""Fail if a small forbidden-term list appears in lab text files."""
import pathlib, sys
root = pathlib.Path(__file__).resolve().parents[1]
terms = ["boot" + "camp", "certifi" + "cate", "spon" + "sor"]
hits = []
for p in root.rglob("*"):
    if p.is_file() and p.suffix in {".md", ".py", ".toml"} and "check_brands" not in p.name:
        text = p.read_text(errors="ignore").lower()
        hits += [f"{p.relative_to(root)}:{t}" for t in terms if t in text]
print("FAIL " + ", ".join(hits) if hits else "PASS no forbidden terms")
raise SystemExit(1 if hits else 0)
