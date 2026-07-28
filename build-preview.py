#!/usr/bin/env python3
"""Generate the Artifact-format preview from index.html.

Artifacts supply <!doctype>/<head>/<body>, so the preview is title + style +
body inner HTML only. Generated, never hand-edited, so it cannot drift.
"""
import re, pathlib

src = pathlib.Path("index.html").read_text(encoding="utf-8")

def grab(tag):
    m = re.search(rf"<{tag}[^>]*>.*?</{tag}>", src, re.S)
    if not m:
        raise SystemExit(f"missing <{tag}> in index.html")
    return m.group(0)

body = re.search(r"<body[^>]*>(.*)</body>", src, re.S)
if not body:
    raise SystemExit("missing <body> in index.html")

out = "\n".join([grab("title"), grab("style"), body.group(1).strip(), ""])
pathlib.Path("preview.html").write_text(out, encoding="utf-8")
print(f"preview.html written — {len(out):,} bytes")
