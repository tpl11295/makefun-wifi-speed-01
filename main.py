"""Make.fun entry: "One Word for Your Wi-Fi Speed Right Now".

Mechanism: escalation. The one word is "Geological" -- it reframes slow
Wi-Fi as geological time, and the note doubles down with a fossil-record
image ("My pages arrive by fossil record.") instead of the generic
"still buffering" line most submissions will use. Specific, surprising,
and concrete rather than a plain complaint about slowness -- the joke
lands because the fossil-record payoff is earned by the word choice.
"""

import os

LINE = "Geological. My pages arrive by fossil record."

# Gate: entry must be 1-180 chars.
if not 1 <= len(LINE) <= 180:
    raise ValueError(f"entry length {len(LINE)} outside 1-180 chars")

output_dir = os.environ.get("OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
