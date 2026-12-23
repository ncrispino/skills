#!/usr/bin/env python3
"""Runnable starting point: three types of one problem, general case then example.

    python references/examples/type_panels.py out/types
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "scripts"))
from figlib import *

f = Fig(1000, 330)
f.zone(8, 8, 984, 314, AMBER_BG)
f.text(24, 34, "Why did the score change?", 16, bold=True, color=AMBER)      # the axis that separates the types

W = 314
TYPES = [  # title, plain definition, icon, example, what is seen
    ("The data", "The examples it is tested on.", "file", "Duplicates are removed.", "a lower score"),
    ("The model", "The system being tested.", "robot", "It is trained for longer.", "a higher score"),
    ("The graders", "The people who judge the answers.", "person", "A stricter grader takes over.", "a lower score"),
]
for i, (title, definition, icon, example, seen) in enumerate(TYPES):
    x = 20 + i * 323
    f.card(x, 48, W, 262)
    f.text(x + 16, 74, title, 15, bold=True, maxw=W - 32)
    f.text(x + 16, 95, definition, 13.5, color=SLATE, maxw=W - 32)
    # general case: the same picture every time, only the defining part differs
    y, mid = 184, x + W / 2
    f.state(x + 56, y); f.state(x + W - 56, y, changed=True)
    f.line([(x + 92, y), (x + W - 92, y)], AMBER, 3)
    f.icon(icon, mid, 130, AMBER, .8)
    f.line([(mid, 150), (mid, y - 5)], AMBER, 2.4)
    f.text(x + 56, 222, "before", 12.5, color=SLATE, anchor="middle")
    f.text(x + W - 56, 222, "after", 12.5, bold=True, color=AMBER, anchor="middle")
    f.tag(x + 10, 242, W - 20)
    f.text(x + 16, 270, example, 14, maxw=W - 32)
    f.pair(x + 16, 293, "Reader sees:", seen, BLUE, size=13.5)
f.save(sys.argv[1] if len(sys.argv) > 1 else "type_panels")
