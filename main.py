#!/usr/bin/env python3
"""The first $1,000 playbook — make.fun bounty entry.

Writes the playbook entry to /output/entry.txt (mode 0644).
Deterministic: the same text on every run.
"""

import os
import stat

def entry_text():
    """Return the playbook entry, assembled from its day-by-day blocks."""
    blocks = [
        "Day 1: build an AI agent that turns messy spreadsheets into clean "
        "weekly reports \u2014 free tools, $0 to start.",
        "Day 2: list it on Fiverr and Upwork at $50 per report, message 20 "
        "small Shopify sellers a day.",
        "Days 3-4: land 4 clients ($200), deliver each report in under an "
        "hour with the agent.",
        "Days 5-7: upsell a $150/month subscription to all 4 ($600), plus 4 "
        "more one-off reports ($200) and 2 rush jobs at $50 extra ($100).",
        "Total: $200 + $600 + $200 + $100 = $1,100. Clients pay via "
        "Fiverr/Upwork escrow or Stripe; money lands in 2-3 days. Reinvest $0 "
        "\u2014 the agent runs on free tiers.",
    ]
    return " ".join(blocks)


def validate(text):
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, over the {MAX_CHARS} limit")
    if not text.strip():
        raise ValueError("entry must not be empty")
    return text


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 900


def main():
    text = validate(entry_text())
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    print(f"wrote {len(text)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
