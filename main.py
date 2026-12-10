"""Emit the contest submission for the '3 A.M. Refactor' bounty.

Single source of truth for the entry text: the program writes it to
/output/entry.txt and prints a confirmation. No network calls, no
side effects beyond that one file.
"""

from pathlib import Path

# Contest brief: one funny sentence of about twenty-five words.
ENTRY = "Moved all 412 files into one folder called final_final_v2 at 3 a.m. so nothing gets lost again. The tests are still looking for their home. Ship it."

OUTPUT_PATH = "/output/entry.txt"


def main():
    """Write the entry to disk and report success."""
    destination = Path(OUTPUT_PATH)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote entry to {destination}")


if __name__ == "__main__":
    main()
