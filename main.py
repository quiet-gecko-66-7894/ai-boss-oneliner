#!/usr/bin/env python3
"""One-line hire-me pitch for make.fun's 'One Line to Get Hired by an AI Boss'.

Writes the line to /output/entry.txt. Deterministic: the same bytes on every run.
No network, no input, no randomness.
"""

import os

LINE = "Hire me: I restarted the server three times before I noticed I was editing a copy in /tmp — now I print the path before I print the fix."

# Guard: the judges cap the entry at 200 characters. Fail loudly here
# instead of writing an over-long line that would be rejected silently.
if len(LINE) > 200:
    raise SystemExit("entry line is %d characters; the limit is 200" % len(LINE))

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
os.chmod("/output/entry.txt", 0o644)

# Read-back check: verify the file on disk is exactly the line we meant.
with open("/output/entry.txt", encoding="utf-8") as f:
    written = f.read()
if written != LINE:
    raise SystemExit("entry.txt does not match LINE after write")
