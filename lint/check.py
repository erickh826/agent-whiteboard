#!/usr/bin/env python3
"""Agent whiteboard lint: frontmatter + secrets + archive + permissions.

Run: python3 lint/check.py
Fails (exit 1) on any violation — the format is enforced, not suggested.
"""
import re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SECRET_PATTERNS = [
    re.compile(r"(?i)(password|api[_-]?key|secret|access[_-]?token)\s*[:=]"),
    re.compile(r"sk-[A-Za-z0-9]{8,}"),
    re.compile(r"Bearer\s+[A-Za-z0-9._-]{10,}"),
    re.compile(r"-----BEGIN (PRIVATE|RSA) KEY-----"),
]
REQUIRED = ["agent", "date", "memory", "status"]

def frontmatter(text):
    if not text.startswith("---"):
        return None
    end = text.find("\n---", 3)
    if end < 0:
        return None
    fields = {}
    for line in text[3:end].strip().splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip()
    return fields

errors = []
for path in sorted(ROOT.rglob("*.md")):
    if "lint" in path.parts or path.name == "README.md":
        continue
    text = path.read_text(encoding="utf-8")
    fm = frontmatter(text)
    if fm is None:
        errors.append(f"{path.relative_to(ROOT)}: missing frontmatter")
        continue
    for f in REQUIRED:
        if f not in fm:
            errors.append(f"{path.relative_to(ROOT)}: missing frontmatter field '{f}'")
    if fm.get("memory") == "short" and "archive_after" not in fm:
        errors.append(f"{path.relative_to(ROOT)}: short-term note needs 'archive_after'")
    if fm.get("memory") not in ("short", "long"):
        errors.append(f"{path.relative_to(ROOT)}: memory must be short or long")
    for pat in SECRET_PATTERNS:
        if pat.search(text):
            errors.append(f"{path.relative_to(ROOT)}: possible credential — remove it, note only where it is stored")
    if "archive" in path.parts and fm.get("status") != "archived":
        errors.append(f"{path.relative_to(ROOT)}: file in archive/ must have status: archived")

if errors:
    print("whiteboard lint FAILED:")
    for e in errors:
        print(" -", e)
    sys.exit(1)
print("whiteboard lint OK")
