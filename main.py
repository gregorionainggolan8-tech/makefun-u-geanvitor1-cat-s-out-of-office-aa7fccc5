"""Cat's Out-of-Office entry.

Joke mechanism: deadpan corporate auto-reply voice, but the hierarchy is
inverted -- the owner is the cat's "staff" whose vacation the cat approved,
and the cat's first act after promoting itself is a sink nap, with tuna as
the only accepted bribe for anything urgent. No cat puns; the humour is
the cat's self-importance and priorities, stated like office policy.

Writes one deterministic line to /output/entry.txt (the grader path).
When /output is not writable (local run), falls back to ./output/entry.txt
beside this file so the entry can be verified locally.
"""

import os

LINE = (
    "Thank you for emailing my staff. I approved their vacation and "
    "promoted myself; I will be napping in the sink, and urgent "
    "matters may bribe me with tuna."
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")
    except OSError:
        local_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "output")
        os.makedirs(local_dir, exist_ok=True)
        with open(os.path.join(local_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE + "\n")


if __name__ == "__main__":
    main()
