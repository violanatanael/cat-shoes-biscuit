"""Biscuit Released Me for Laundry.

A one-line excuse for being late: Biscuit sat on both shoes at 8:41,
stared through the narrator's soul, and granted release only after a
promise of the warm laundry was made.

Running this module writes that single line to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default /output).
"""

import os
from pathlib import Path

ENTRY_LINE = (
    "Sorry I'm late: Biscuit sat on both shoes at 8:41, stared through "
    "my soul, and released me only after I promised him the warm laundry."
)


def write_entry() -> Path:
    """Write the cat-shoes line to entry.txt and return the file path."""
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY_LINE + "\n", encoding="utf-8")
    entry_path.chmod(0o644)
    return entry_path


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(ENTRY_LINE)} characters)")
