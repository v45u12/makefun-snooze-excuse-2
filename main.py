"""One-line excuse for hitting snooze, bargained like a true professional."""

import os

ENTRY = (
    "Okay, counteroffer: five more minutes now, and tomorrow I get up "
    "on the first ring like a functioning adult — two peaceful mornings "
    "for one snooze, final offer."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
