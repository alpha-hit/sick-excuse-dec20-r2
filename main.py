#!/usr/bin/env python3
"""One-line sick excuse entry (round 2 polish).

Candidates drafted in this session:
1. "Can't come in: I sneezed at 6:12, my watch dialed 911, the cat stole
   my ID badge, and HR just approved her timesheet for my shift."
   CHOSEN: relatable morning specifics, each clause escalates, and the
   final HR/timesheet twist lands as a clean workplace punchline.
2. "I have a fever of 102, chills, and a cough so dramatic my neighbour
   left soup, a thermometer, and a note saying 'we can hear the finale'."
   Rejected: warm and vivid, but the ending is softer and slower.
3. "My stomach filed a noise complaint against itself at 3 a.m., the
   bathroom's booked solid till noon, and I'm the only witness willing
   to testify."
   Rejected: funny image, but the legal/witness angle echoes the
   underperforming round-1 approach, so it was dropped for a fresh angle.
"""

import os

ENTRY = (
    "Can't come in: I sneezed at 6:12, my watch dialed 911, "
    "the cat stole my ID badge, and HR just approved her timesheet "
    "for my shift."
)


def main():
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
