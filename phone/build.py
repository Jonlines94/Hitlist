#!/usr/bin/env python3
"""Builds the shared hit list website (desktop and phone) (claude.ai artifact 2380a9fb-9a6c-4542-8104-e4561fb878c4,
https://claude.ai/artifact/5PGpH5A3ptYwaPvX29ua4s) with the current hitlist.json built in.
After changing hitlist.json: python3 phone/build.py, then republish phone/index.html to that artifact.
Jon's ticks live in the artifact's database (collection "ticks", one document per step id) and are not touched."""
import json, pathlib
here = pathlib.Path(__file__).parent
d = json.loads((here.parent / "hitlist.json").read_text(encoding="utf-8"))
page = (here / "template.html").read_text(encoding="utf-8").replace("__DATA__", json.dumps(d, ensure_ascii=False).replace("<", "\\u003c"))
(here / "index.html").write_text(page, encoding="utf-8")
print(f"phone/index.html built with list version {d['version']}")
