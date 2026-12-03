"""Write the late-for-work excuse to entry.txt.

The contest wants one line, at most 120 characters: the
funniest excuse for being late to work, spoken by the late
employee at the office door. This provisional line gives the
office pond's goose the job of security. It checks the
speaker's badge like a guard, finds the check wanting, and
chases him back to the car park, so the lateness is caused
by being sent back to where the morning started. The badge
is the one concrete detail, the goose is the twist, and
the punch closes on the car park.

Revision note: the word "back" stays. A shorter variant
without it saved five characters but lost the escalation,
the sense of being returned to the start and having to
cross the pond again. The cause is physical, the picture
lands on the first read, and the line can be said flat to
a manager holding the office door. The tournament winner
replaces this line by direct revision of this file, with
the two-run test repeated after the change.
"""

import os

ENTRY = (
    "Sorry I'm late, a goose by the office pond checked my badge, "
    "then chased me back to the car park."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 120


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 120 characters, not
    # only white space, on one line. Fail loudly here rather
    # than write an entry the judge would never see.
    assert 1 <= len(text) <= MAX_CHARS, "entry outside 1-120 gate"
    assert text.strip(), "entry is only white space"
    assert "\n" not in text, "entry must stay on one line"
    text.encode("utf-8")


def write_entry():
    check_gate(ENTRY)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    return path


if __name__ == "__main__":
    write_entry()
