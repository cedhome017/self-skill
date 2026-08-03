#!/usr/bin/env python3
import re, sys
from pathlib import Path

REQUIRED = ["<!doctype html", "<style", "<script", "aria-label", "prefers-reduced-motion"]

def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: validate_single_html.py <output.html>")
    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8-sig")
    errors = [f"missing marker: {x}" for x in REQUIRED if x.lower() not in text.lower()]
    if re.search(r"__(?:[A-Z0-9_]+)__|\{\{[^}]+\}\}", text): errors.append("unresolved placeholder found")
    if re.search(r"<(?:link|script)[^>]+(?:href|src)=[\"']https?://", text, re.I): errors.append("external CSS or JavaScript dependency found")
    if not re.search(r"data:image/(?:png|jpeg|webp);base64,", text, re.I): errors.append("no embedded overview image found")
    if not re.search(r"回到?(?:簡報|課程)?首頁|回首頁", text): errors.append("home navigation label not found")
    if errors:
        print("INVALID")
        print("\n".join(f"- {e}" for e in errors))
        raise SystemExit(1)
    print(f"VALID: {path.name} ({path.stat().st_size} bytes)")

if __name__ == "__main__": main()
