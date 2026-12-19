# Writes the entry text (one excuse sentence, 18 words) to entry.txt.
import os

ENTRY = (
    "Sorry, my reminder popped up during another meeting, so I snoozed "
    "it and accidentally snoozed this meeting too."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
