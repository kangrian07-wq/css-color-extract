#!/usr/bin/env python3
"""Extract the color palette actually used in CSS files.

Scans stylesheets for hex, rgb()/rgba(), hsl()/hsla() and common named
colors, normalizes hex to lowercase #rrggbb, and prints a
frequency-sorted palette -- handy for design audits and spotting the
eleven slightly-different grays. Standard library only.
"""
import argparse, re, sys
from collections import Counter

NAMED = {"black","white","red","green","blue","yellow","orange","purple","pink",
         "gray","grey","silver","maroon","olive","lime","aqua","teal","navy",
         "fuchsia","coral","salmon","gold","beige","ivory","turquoise","violet",
         "indigo","crimson","tomato","khaki","lavender","skyblue","steelblue"}

def extract(css):
    css = re.sub(r"/\*.*?\*/", "", css, flags=re.S)
    counts = Counter()
    for m in re.finditer(r"#([0-9a-fA-F]{3,8})\b", css):
        h = m.group(1).lower()
        if len(h) == 3: h = "".join(c * 2 for c in h)
        if len(h) in (6, 8): counts["#" + h[:6]] += 1
    for m in re.finditer(r"\b(rgba?|hsla?)\(([^)]*)\)", css, re.I):
        counts[f"{m.group(1).lower()}({re.sub(r' ', '', m.group(2).strip())})"] += 1
    for m in re.finditer(r":\s*([a-zA-Z]+)\b", css):
        if m.group(1).lower() in NAMED:
            counts[m.group(1).lower()] += 1
    return counts

def main(argv=None):
    p = argparse.ArgumentParser(description="Extract a color palette from CSS files.")
    p.add_argument("files", nargs="*", help="CSS files (default: stdin)")
    p.add_argument("--min", type=int, default=1, help="only colors used at least N times")
    a = p.parse_args(argv)
    total = Counter()
    if a.files:
        for f in a.files: total.update(extract(open(f, encoding="utf-8", errors="replace").read()))
    else:
        total.update(extract(sys.stdin.read()))
    for color, n in total.most_common():
        if n >= a.min: print(f"{color}\t{n}")
    print(f"{len(total)} distinct colors", file=sys.stderr)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
