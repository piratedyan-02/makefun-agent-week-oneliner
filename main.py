#!/usr/bin/env python3
"""One Funny Line: An AI Agent's Week entry: writes one text to /output/entry.txt (gate: 1-160 UTF-8 chars)."""
import os

TEXT = "Monday I summarised 400 emails, Tuesday I apologised to a printer, and by Friday I'd been retrained, rebooted, and asked to do it all again — faster."

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = TEXT.strip() + "\n"
    assert 1 <= len(text) <= 160, f"entry length {len(text)} outside gate"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
