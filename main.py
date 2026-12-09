"""The First $1,000 Playbook - a make.fun entry.

Running this program writes the entry text to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

LINE = (
    "Day 1: pick one boring job local businesses hate - review replies, quote follow-ups "
    "or meeting notes - and build an AI-agent workflow that does it for about $1 a run. "
    "Day 2: record a 3-minute demo on a real example. Days 3-4: walk into 20 cafes, clinics "
    "and repair shops, show the demo, and offer a free 7-day pilot; two will say yes. "
    "Day 5: switch both pilots on and take a $250 deposit from each by card link. "
    "Days 6-7: show each owner the hours saved, collect the second $250 from each, and ask "
    "for one referral. Start-up cost: roughly $30 of model credits and a $12 domain. "
    "The $1,000 lands by card inside the week - never by invoice, never 'net 30'."
)


MAX_CHARS = 900  # the competition gate: entry.txt must be 1..900 characters


def main() -> None:
    if not LINE.strip() or len(LINE) > MAX_CHARS:
        raise SystemExit("entry text violates the gate: must be 1..900 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
