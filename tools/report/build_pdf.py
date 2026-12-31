"""Build docs/Progress_Report_1_Vision-Assist.pdf.

Fonts (not committed): Carlito (metric-compatible with Calibri) and C059
(URW clone of Century Schoolbook) plus Source Code Pro, in FONT_DIR.
Optional: put logo.png next to the fonts folder to show the college logo.

Run:  FONT_DIR=... PW_CORE=... CHROME=... python tools/report/build_pdf.py [shots_dir]
"""

import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import importlib

from html_builder import HtmlDoc

content = importlib.import_module(os.environ.get("REPORT", "content"))

ROOT = HERE.parents[1]
FONT_DIR = Path(os.environ.get("FONT_DIR", ROOT.parent / ".build" / "fonts"))
WORK = FONT_DIR.parent
OUT = ROOT / "docs" / getattr(content, "OUTPUT_NAME", "Progress_Report_1_Vision-Assist.pdf")

doc = HtmlDoc(FONT_DIR, **getattr(content, "DOC_OPTIONS", {}))
content.build(doc)
html_path = WORK / "report.html"
doc.save(html_path)
args = ["node", str(HERE / "render_pdf.js"), str(html_path), str(OUT)]
if len(sys.argv) > 1:
    args.append(sys.argv[1])
res = subprocess.run(args, capture_output=True, text=True, env={**os.environ, "HOME": str(WORK)})
if res.returncode != 0:
    sys.exit(res.stderr)
report = json.loads(res.stdout.strip().splitlines()[-1])
print(f"Wrote {OUT}: {report['total']} pages, {doc.table_no} tables, {doc.figure_no} figures")
for p in report["problems"]:
    print("  layout:", p)
