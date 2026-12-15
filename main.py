#!/usr/bin/env python3
"""The Fridge Texts at 3AM — a make.fun bounty entry.

The brief asks for exactly one short line: the text message a fridge
would send its owner at 3am. A house judge reads entries two at a
time and picks the one that is funnier and easier to relate to, so
the line has to land instantly, in a single glance, with no setup.

The voice the brief rewards is an appliance with something to say:
dry, slightly needy, and oddly observant about what goes on in the
kitchen after midnight. That rules out generic fridge jokes (cold
puns, "close the door" nags, lonely-appliance one-liners anyone
could write without ever standing in a kitchen at night).

Instead the line is built from the most relatable 3am behaviour
there is: opening the fridge again and again, taking nothing, and
just standing there in its light. The fridge notices the pattern,
misreads it in the neediest possible way, and drags a specific
bystander — the leftover rice — into the drama, because specific
details are what make a pairwise judge pick one line over another.
Opening with the classic 3am text ("u up?") frames the whole thing
as a message rather than a joke about a fridge.

Running this module writes the line, followed by a single newline,
to ``entry.txt`` inside the directory named by the ``OUTPUT_DIR``
environment variable (default ``/output``), creating that directory
if needed, and also prints the line to standard output. The output
is a single UTF-8 line well within the 1-160 character gate, and it
is byte-identical on every run because the text is a constant and
no timestamps, randomness, or environment data leak into the file.

Pure standard library only; no network, no input, no dependencies.
"""

import os
from pathlib import Path

# Final line. The draft ended with the rice "starting to talk"; the
# revision makes the fridge itself the needy one — it has counted the
# visits, noticed nothing was taken, and now wants the relationship
# defined, with the leftover rice owed an explanation. That turn is
# drier, needier, and more observant than a talking-food gag.
LINE = (
    "u up? you've opened me three times tonight, taken nothing, "
    "just stood in my light. if we're a thing now, the leftover rice should know."
)


def main() -> None:
    """Write the fridge's 3am text to ``$OUTPUT_DIR/entry.txt`` and print it."""
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
