"""The Word You'd Delete From the Dictionary — one word, gone forever.

The bounty asks for a single word, at most 77 characters, that the
entrant would erase from the dictionary forever. The word below is the
only escape hatch from every newsletter you never signed up for: delete
it and nobody can ever leave a mailing list again. Erasing the exit is
the pettiest possible deletion, and that is the joke.

Running this program writes the word to $MAKEFUN_OUTPUT_DIR/entry.txt
(or /output/entry.txt when that variable is unset).
"""

import os
from pathlib import Path

ENTRY = "Unsubscribe"


def get_entry() -> str:
    """Return the word exactly as it should be judged."""
    return ENTRY


def write_entry() -> Path:
    """Write the word to entry.txt with no trailing newline."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(get_entry(), encoding="utf-8")
    return target


def main() -> None:
    target = write_entry()
    print(f"Wrote {len(get_entry())} characters to {target}")


if __name__ == "__main__":
    main()
