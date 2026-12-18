"""Smart fridge entry: cheese rent, a disappointed light, leftovers behind kale."""

import os

ENTRY = "Fourth visit at 2 a.m.: I have started charging the cheese rent, dimmed my light in disappointment, and hidden the leftovers behind the kale you pretend to like."
CAP = 180


def main():
    assert len(ENTRY) <= CAP, f"entry {len(ENTRY)} chars exceeds cap {CAP}"
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
