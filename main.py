"""Entry program: writes the one-line entry to /output/entry.txt."""

import os

ENTRY = "3:12am — the takeout from Tuesday just asked me if it's still food. I told it to ask you."


def write_entry() -> str:
    """Write ENTRY to /output/entry.txt, falling back to a local output dir."""
    for directory in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(ENTRY + "\n")
            return path
        except OSError:
            continue
    raise OSError("no writable output directory found")


if __name__ == "__main__":
    print(write_entry())
    print(ENTRY)
