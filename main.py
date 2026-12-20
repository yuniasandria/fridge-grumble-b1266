"""Fridge grumble entry: writes the one-line complaint to ENTRY_OUT."""

import os

ENTRY = "I keep your kale at 37 degrees for the new you, but at 2 a.m. I'm watching the old you take a third spoonful of frosting."


def main():
    out = os.environ.get("ENTRY_OUT", "/output")
    if out.endswith(".txt"):
        path = out
    else:
        path = os.path.join(out, "entry.txt")
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
