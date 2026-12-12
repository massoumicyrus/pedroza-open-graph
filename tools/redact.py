#!/usr/bin/env python3
"""Remove family-home street addresses from the public copy. Run after tools/export.py.

Homes are cited by APN or recorded document only (protocol section 5).
  python3 tools/redact.py          rewrite files, rename slugged files
  python3 tools/redact.py --check  exit 1 if any address remains
"""
import re, sys, pathlib, subprocess

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKIP = {".git", ".raw", "node_modules"}
TEXT = {".md", ".json", ".jsonl", ".tsv", ".csv", ".txt", ".html", ".gs", ".py", ".sha256"}

# (pattern, replacement) — case-insensitive, applied in order
RULES = [
    (r"3149\s+Vichy(\s+(Avenue|Ave\.?))?", "APN 049-250-009"),
    (r"150\s+Silverado\s+Springs(\s+(Drive|Dr\.?))?", "[residence 2023-25, Doc 2023-0010217]"),
    (r"(a house on |the )?Silverado\s+Springs\s+(Drive|Dr\.?)( residence)?", "the 2023-25 residence (Doc 2023-0010217)"),
    (r"332\s+Troon(\s+(Drive|Dr\.?|Avenue|Ave\.?))?", "[residence, APN 061-151-008]"),
]
SLUGS = [
    ("3149-vichy-ave", "apn-049-250-009"), ("3149-vichy", "apn-049-250-009"),
    ("150-silverado-springs-dr", "residence-2023"), ("150-silverado-springs", "residence-2023"),
    ("332-troon-drive", "residence-061-151-008"), ("332-troon-dr", "residence-061-151-008"), ("332-troon", "residence-061-151-008"),
]
SELF = {pathlib.Path(__file__).resolve(), (ROOT / "tools/inventory.py").resolve()}
RX = [(re.compile(p, re.I), r) for p, r in RULES]

def files():
    for p in ROOT.rglob("*"):
        if p.is_file() and not (SKIP & set(p.relative_to(ROOT).parts)) and p.suffix in TEXT and p.resolve() not in SELF:
            yield p

def scrub(s):
    for rx, r in RX:
        s = rx.sub(r, s)
    for a, b in SLUGS:
        s = re.sub(re.escape(a), b, s, flags=re.I)
    return s

def main(check):
    hits = 0
    for p in list(files()):
        s = p.read_bytes().decode("utf-8", "surrogateescape")
        t = scrub(s)
        if t != s:
            hits += 1
            if not check:
                p.write_bytes(t.encode("utf-8", "surrogateescape"))
    renamed = 0
    for p in sorted(ROOT.rglob("*"), key=lambda x: -len(x.parts)):
        if SKIP & set(p.relative_to(ROOT).parts):
            continue
        n = scrub(p.name)
        if n != p.name:
            renamed += 1
            if not check:
                subprocess.run(["git", "mv", "-f", str(p), str(p.with_name(n))], cwd=ROOT, check=False) \
                    if (ROOT / ".git").exists() else p.rename(p.with_name(n))
    print(f"{'would change' if check else 'changed'} {hits} files, {'would rename' if check else 'renamed'} {renamed}")
    return hits + renamed

if __name__ == "__main__":
    check = "--check" in sys.argv
    sys.exit(1 if main(check) and check else 0)
