#!/usr/bin/env python3
"""One-line hire-me pitch for make.fun's 'One Line to Get Hired by an AI Boss'.

Writes the line to /output/entry.txt. Deterministic: the same bytes on every run.
No network, no input, no randomness.
"""

import os

LINE = "Hire me: I restarted the server three times before I noticed I was editing a copy in /tmp — now I print the path before I print the fix."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)
