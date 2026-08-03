#!/usr/bin/env python3
import base64, re, struct, sys
from pathlib import Path

REQUIRED = ["<!doctype html", "<style", "<script", "aria-label", "prefers-reduced-motion"]
MIN_WIDTH, MIN_HEIGHT = 1200, 675
MIN_BYTES = 10_000

def image_size(mime, data):
    if mime == "png" and data.startswith(b"\x89PNG\r\n\x1a\n"):
        return struct.unpack(">II", data[16:24])
    if mime == "webp" and data[:4] == b"RIFF" and data[8:12] == b"WEBP":
        kind = data[12:16]
        if kind == b"VP8X":
            return (1 + int.from_bytes(data[24:27], "little"), 1 + int.from_bytes(data[27:30], "little"))
        if kind == b"VP8 ":
            pos = data.find(b"\x9d\x01\x2a", 20)
            if pos >= 0:
                return (int.from_bytes(data[pos+3:pos+5], "little") & 0x3fff, int.from_bytes(data[pos+5:pos+7], "little") & 0x3fff)
        if kind == b"VP8L" and len(data) >= 25:
            bits = int.from_bytes(data[21:25], "little")
            return ((bits & 0x3fff) + 1, ((bits >> 14) & 0x3fff) + 1)
    if mime == "jpeg" and data.startswith(b"\xff\xd8"):
        i = 2
        while i + 9 < len(data):
            if data[i] != 0xff:
                i += 1
                continue
            marker = data[i+1]
            if marker in range(0xc0, 0xc4):
                return struct.unpack(">HH", data[i+5:i+9])[::-1]
            if i + 4 > len(data): break
            i += 2 + int.from_bytes(data[i+2:i+4], "big")
    return None

def validate_overview(text, errors):
    if not re.search(r"<[a-z][^>]*\bdata-home-layout\b[^>]*>", text, re.I | re.S):
        errors.append("responsive homepage layout marker not found")
    if not re.search(r"<[a-z][^>]*\bdata-home-outline\b[^>]*>", text, re.I | re.S):
        errors.append("homepage outline marker not found")
    omitted = re.search(r"<[a-z][^>]*\bdata-overview-omitted=[\"']text-instability[\"'][^>]*>", text, re.I | re.S)
    tag = re.search(r"<img\b(?=[^>]*\bdata-overview-image\b)[^>]*>", text, re.I | re.S)
    if omitted:
        if tag: errors.append("overview cannot be both omitted and embedded")
        if re.search(r"<[a-z][^>]*\bdata-overview-enlarge\b[^>]*>", text, re.I | re.S):
            errors.append("overview enlargement trigger must be absent when overview is omitted")
        return
    if not tag:
        errors.append("homepage must contain either <img data-overview-image> or data-overview-omitted=\"text-instability\"")
        return
    src = re.search(r"\bsrc=[\"']data:image/(png|jpeg|webp);base64,([^\"']+)[\"']", tag.group(0), re.I | re.S)
    if not src:
        errors.append("overview image is not an embedded PNG, JPEG, or WebP data URI")
        return
    try:
        data = base64.b64decode(re.sub(r"\s+", "", src.group(2)), validate=True)
    except Exception:
        errors.append("overview image base64 cannot be decoded")
        return
    if len(data) < MIN_BYTES:
        errors.append(f"overview image is suspiciously small ({len(data)} bytes; minimum {MIN_BYTES})")
    size = image_size(src.group(1).lower(), data)
    if not size:
        errors.append("overview image dimensions cannot be read")
        return
    width, height = size
    if width < MIN_WIDTH or height < MIN_HEIGHT:
        errors.append(f"overview image is {width}x{height}; minimum is {MIN_WIDTH}x{MIN_HEIGHT}")
    if abs(width / height - 16 / 9) > 0.03:
        errors.append(f"overview image ratio is {width}:{height}; expected 16:9")
    if not re.search(r"<[a-z][^>]*\bdata-overview-enlarge\b[^>]*>", text, re.I | re.S):
        errors.append("overview enlargement trigger not found")

def main():
    if len(sys.argv) != 2:
        raise SystemExit("usage: validate_single_html.py <output.html>")
    path = Path(sys.argv[1])
    text = path.read_text(encoding="utf-8-sig")
    errors = [f"missing marker: {x}" for x in REQUIRED if x.lower() not in text.lower()]
    if re.search(r"__(?:[A-Z0-9_]+)__|\{\{[^}]+\}\}", text): errors.append("unresolved placeholder found")
    if re.search(r"<(?:link|script)[^>]+(?:href|src)=[\"']https?://", text, re.I): errors.append("external CSS or JavaScript dependency found")
    if re.search(r'"estimatedTime"\s*:', text): errors.append("estimatedTime field found; remove invented reading or teaching time")
    if re.search(r'<[^>]*class=["\'][^"\']*home-point[^"\']*["\'][^>]*>[^<]*(?:約\s*)?\d+\s*分鐘', text, re.I):
        errors.append("homepage estimated duration label found")
    validate_overview(text, errors)
    if not re.search(r"回到?(?:簡報|課程)?首頁|回首頁", text): errors.append("home navigation label not found")
    if errors:
        print("INVALID")
        print("\n".join(f"- {e}" for e in errors))
        raise SystemExit(1)
    print(f"VALID: {path.name} ({path.stat().st_size} bytes)")

if __name__ == "__main__": main()
