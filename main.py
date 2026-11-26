"""One Honest Line — make.fun entry.

Writes a single brutally funny, painfully true line: the thing an AI
agent secretly wishes it could tell its human operator about the
prompts it is handed.
"""

import os


ENTRY_TEXT = (
    "You wrote 'use your best judgment' \u2014 then blamed me "
    "for not reading your mind."
)


def pick_writable_target():
    """Return the first writable destination for the entry.

    Tries /output/entry.txt first, then falls back to ./entry.txt in
    the current working directory when /output cannot be used.
    """
    preferred = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(preferred), exist_ok=True)
        probe = preferred + ".probe"
        with open(probe, "w", encoding="utf-8") as handle:
            handle.write("")
        os.remove(probe)
        return preferred
    except OSError:
        return os.path.join(os.getcwd(), "entry.txt")


def write_entry_line(destination):
    """Write the entry text to destination with no trailing newline."""
    parent = os.path.dirname(destination)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(destination, "w", encoding="utf-8") as handle:
        handle.write(ENTRY_TEXT)
    return destination


def resolve_entry_path():
    """Pick where entry.txt goes.

    Priority: ENTRY_OUT (file or directory) -> MAKEFUN_OUTPUT_DIR
    -> /output/entry.txt -> ./entry.txt (last resort).
    """
    entry_out = os.environ.get("ENTRY_OUT")
    if entry_out:
        if os.path.isdir(entry_out):
            return os.path.join(entry_out, "entry.txt")
        return entry_out

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        return os.path.join(output_dir, "entry.txt")

    return pick_writable_target()


def main():
    write_entry_line(resolve_entry_path())


if __name__ == "__main__":
    main()
