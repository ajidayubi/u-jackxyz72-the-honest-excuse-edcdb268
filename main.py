"""The Honest Excuse -- one line you could actually send your boss.

Drafting notes
--------------
Most excuses for a missed deadline fail one of two ways: they blame
someone else, which a boss reads as evasion, or they confess so much
that sending them feels worse than the delay. This line tries to sit
in the narrow middle.

It opens with the apology, before any explanation, so the first thing
the boss receives is ownership rather than a defence. That ordering is
what makes it sendable: nobody has to brace for an argument.

The confession itself is small and specific. Saying yes too early --
agreeing before the work was understood -- is a mistake almost every
manager has personally made, so it reads as relatable instead of
careless. It also quietly explains the missed deadline without
inventing an external disaster.

The humour comes from the arithmetic. Two whole days were burned
avoiding a question that would have taken two minutes. The contrast
is funny because it is disproportionate, and honest because embarrassment,
not laziness, is named as the real cause. Ending on "saved both" hands
the boss a shared stake in the lesson: next time, the quick question
protects their schedule too.

One line, no excuses stacked on excuses, and a fix implied for next
time. That is the whole entry.
"""

import os

LINE = (
    "Sorry \u2014 I said yes before I understood it, then spent two days "
    "too embarrassed to ask the two-minute question that would have "
    "saved both."
)

# The gate wants a single line of 1-280 UTF-8 characters, never blank.
# Fail loudly here rather than write an entry the grader would reject.
assert LINE.strip() and "\n" not in LINE and 1 <= len(LINE) <= 280


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
