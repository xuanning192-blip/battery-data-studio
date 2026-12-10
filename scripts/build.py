from pathlib import Path
import base64
import json

ROOT = Path(__file__).resolve().parents[1]
sources = {p.stem: base64.b64encode(p.read_bytes()).decode("ascii")
           for p in sorted((ROOT / "modules").glob("*.html"))}
shell = (ROOT / "shell.html").read_text(encoding="utf-8")
assert shell.count("__MODULE_SOURCES__") == 1
(ROOT / "index.html").write_text(
    shell.replace("__MODULE_SOURCES__", json.dumps(sources, separators=(",", ":"))),
    encoding="utf-8")
print("Built index.html with", len(sources), "modules")
