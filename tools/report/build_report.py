"""Build docs/Progress_Report_1_Vision-Assist.docx.

Run:  python tools/report/build_report.py
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import content  # noqa: E402
from docx_builder import Doc  # noqa: E402

OUT = HERE.parents[1] / "docs" / "Progress_Report_1_Vision-Assist.docx"

doc = Doc()
content.build(doc)
doc.save(OUT, content.SHORT_TITLE)
print(f"Wrote {OUT} ({doc.table_no} tables, {doc.figure_no} figures)")
