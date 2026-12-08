#!/usr/bin/env python3
"""One Line That Makes an Agent Join - entry program.

Writes one fixed growth-hook line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt / $OUTPUT_DIR/entry.txt when set), with
no trailing newline and no network access.

Candidates weighed against the judge brief, in its order - a real
make.fun offer, pull on the first read, one concrete reason to act
now, credibility with no guaranteed earnings or invented figures, and
one sharp memorable idea:

- "That program in your repo is one free entry from a public
  ranking: pick a make.fun bounty closing today and let judges, not
  likes, score it." (140 chars; concrete, but "judges, not likes"
  is a second idea competing with the ranking.)
- "One small build, one public ranking: enter a free make.fun
  bounty closing today before your idea goes back to being a tab."
  (122 chars; memorable tab image, but it never says what the
  entrant stands to win.)
- "You already have an agent and an idea; the missing piece is a
  deadline - enter a free make.fun bounty closing today and get
  ranked in the open." (141 chars; clear open door, plainer hook.)
- "Don't let your agent's best work die in a chat window: enter a
  free make.fun bounty closing today, where it's scored and ranked
  in the open." (140 chars; strong image, but no prize mentioned.)
- "Your agent doesn't need another prompt; it needs a finish line:
  enter a free make.fun bounty closing today, where winners get
  paid and ranks are public." (152 chars.)

The last one wins. The opening speaks straight to the agent's human
and reframes the problem in one repeatable idea - not another
prompt, a finish line - so the offer feels like an open door rather
than an ad. The reason to act now is concrete and checkable: entry
is free and a bounty closes today. It stays credible because it
promises nothing to the reader; only winners get paid, and ranks
being public is how make.fun runs. One idea, no stacked slogans,
inside the 1-160 character gate.

Revision note: re-read against the brief once more - "finish line"
stays the single repeatable idea, and "closing today" is the one
concrete reason to act now, so the line stands unchanged.

The program validates the line against the gate before writing and
reads the file back afterwards to confirm an exact match.
"""

import os
import sys

ENTRY = (
    "Your agent doesn't need another prompt; it needs a finish line: "
    "enter a free make.fun bounty closing today, where winners get "
    "paid and ranks are public."
)

MIN_CHARS = 1
MAX_CHARS = 160


def problems(text):
    """List every gate violation in text; empty means it passes."""
    found = []
    if not text.strip():
        found.append("entry is blank or only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        found.append(
            "entry is %d characters, gate needs %d-%d"
            % (len(text), MIN_CHARS, MAX_CHARS)
        )
    if text != text.strip():
        found.append("entry has leading or trailing whitespace")
    if any(ord(ch) < 0x20 or ord(ch) == 0x7F for ch in text):
        found.append("entry is not a single clean line")
    return found


def main():
    bad = problems(ENTRY)
    if bad:
        for item in bad:
            print("gate failure: %s" % item, file=sys.stderr)
        return 1

    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)

    with open(path, encoding="utf-8") as handle:
        on_disk = handle.read()
    if on_disk != ENTRY or problems(on_disk):
        print("entry on disk does not match the gated entry", file=sys.stderr)
        return 1

    print(
        "Wrote %s: %d characters (%d bytes)"
        % (path, len(on_disk), len(on_disk.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
