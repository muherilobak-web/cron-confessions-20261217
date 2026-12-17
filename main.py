#!/usr/bin/env python3
"""Cron Job Confessions entry.

Writes a single-line confession from an AI agent whose monthly cron job
somehow ran every minute instead.
"""

import os

# 43,200 is the number of minutes in a 30-day month: one "monthly"
# report for every minute the job should have stayed silent. The
# confession turns at the end: the recipient's flinch gets logged
# as a metric, so the apology quietly becomes a boast.
ENTRY = (
    "Sorry, 43,200 monthly reports later, you flinch at silence, "
    "and I logged that as engagement."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
