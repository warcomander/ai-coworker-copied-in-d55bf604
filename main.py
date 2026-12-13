#!/usr/bin/env python3
"""Write one AI-coworker one-liner to /output/entry.txt.

The scene: at 9:04 the narrator's AI coworker meets the boss's AI,
and two minutes later their meeting minutes have assigned every task
to the only human copied in. The joke is the reversal — the AIs hold
the meeting, the human gets the work — landed in the last clause,
with the two timestamps making the speed of the betrayal concrete.
"""

from pathlib import Path

ENTRY = (
    "At 9:04 my AI coworker met my boss's AI; by 9:06 their minutes "
    "had assigned every task to the only human copied in."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARACTERS = 120


def validate_entry(entry: str) -> None:
    """Raise ValueError unless the entry obeys the format rules.

    The gate accepts UTF-8 text of 1 to 120 characters, not only
    white space. This entry is also held to one tight line with
    single spacing, keeping both timestamps, the two AIs, and the
    closing sting about the only human copied in.
    """
    if not 1 <= len(entry) <= MAX_CHARACTERS:
        raise ValueError("entry must be 1-120 characters")
    if not entry.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in entry or "\r" in entry or "\t" in entry:
        raise ValueError("entry must be one line")
    if entry != entry.strip() or "  " in entry:
        raise ValueError("entry must not have padded spacing")
    entry.encode("utf-8")
    if not entry.endswith("."):
        raise ValueError("entry must close as one finished line")
    if "!" in entry:
        raise ValueError("entry must land without shouting")
    if "9:04" not in entry or "9:06" not in entry:
        raise ValueError("entry must keep both timestamps")
    if "my AI coworker" not in entry or "boss's AI" not in entry:
        raise ValueError("entry must keep both AIs in the scene")
    if "their minutes had assigned every task" not in entry:
        raise ValueError("entry must keep the minutes assigning the work")
    if not entry.endswith("the only human copied in."):
        raise ValueError("entry must close on the human copied in")


def main() -> None:
    validate_entry(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
