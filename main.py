"""Biscuit Released Me for Laundry — one line to /output/entry.txt."""
import os

LINE = "Sorry I'm late: Biscuit sat on both shoes at 8:41, stared through my soul, and released me only after I promised him the warm laundry."


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
