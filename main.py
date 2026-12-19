# One excuse, written to entry.txt for the judge.
# The joke: a snooze button meant for a reminder, applied by
# accident to the meeting itself.  It stays sayable to a boss
# because the fault is the speaker's own thumb, nobody else's,
# and the twist lands in the final three words: this meeting too.
import os

ENTRY = (
    "Sorry, my reminder popped up mid-meeting, so I snoozed it "
    "and accidentally snoozed this meeting too."
)


def deliver():
    # MAKEFUN_OUTPUT_DIR is where the grader collects entry.txt.
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    deliver()
