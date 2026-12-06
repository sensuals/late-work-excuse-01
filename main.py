"""Write the late-for-work excuse to entry.txt.

The contest wants one line, at most 120 characters: the
funniest excuse for being late to work, spoken by the late
employee at the office door. This line loses two chess
games by 9:10, which proves the lateness on the clock,
then turns the two losses into the qualification for paid
work: decoy losses to tourists on Saturdays at five
dollars a loss. The hustler hires the speaker because
losing twice is the audition, and the wage lands as the
last words.

Round 1 record: the first entry (a courier, three flights,
a wardrobe) ranked 544 of 2,442 with a 57.28% win rate.
Round 2 record: its replacement (locked in the shower,
miming "spare key", rescued with a spoon) ranked 681 of
3,082 with a 49.89% win rate, outside the top-500 final
contenders. The spoon payoff carried no consequence the
speaker could not walk away from, while the strongest
rival lines end on a status change: a band joined, a
candidate hired, a wage agreed. Seven judges dueled
replacements against the spoon entry, its round-2
neighbours, and the strongest rival benchmarks, in both
display orders, with the round-2 calibration applied:
logic holes lose, status escalation wins. This chess
line beat the spoon entry under every judge, beat the
trombone-band and piano benchmarks in both orders in the
final duel, and lost narrowly to the lift-interview
benchmark, whose trap is forced where chess is chosen.
Dupcheck against the rival field found no chess, hustler,
or decoy mechanism twin. The line stays sayable flat to
a manager at the office door: beaten by 9:10, hired to
lose, paid per loss.
"""

import os

ENTRY = (
    "Sorry I'm late \u2014 a chess hustler beat me twice by 9:10, "
    "then hired me as decoy to lose to tourists Saturdays, $5 a loss."
)
OUTPUT_NAME = "entry.txt"
MAX_CHARS = 120


def check_gate(text):
    # The sealed gate: UTF-8 text of 1 to 120 characters, not
    # only white space, on one line. This entry sits exactly
    # on the 120-character ceiling, so the length assert is
    # the load-bearing check. Fail loudly here rather than
    # write an entry the judge would never see.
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
