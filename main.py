"""Puddle Over Your Meeting."""

import os
from pathlib import Path

ENTRY = (
    "Dave, I didn't snap at 8:47 AM to soak your Linda slides; "
    "after 142 faithful drizzles, I finally chose the puddle over "
    "another meeting you were praying rain would cancel."
)


def main() -> None:
    # Bounty gate: UTF-8 text of 1 to 200 characters, one sentence.
    assert 120 <= len(ENTRY.encode("utf-8")) <= 200, len(ENTRY)
    assert "Dave" in ENTRY and "Linda" in ENTRY
    assert "8:47 AM" in ENTRY and "142" in ENTRY
    assert "\n" not in ENTRY, "one line only"
    # One sentence: the only full stop is the final one, so the
    # excuse cannot be read as two sentences by the judge.
    assert ENTRY.count(".") == 1 and ENTRY.endswith("would cancel.")
    # Shape: denial first, service record second, and the twist --
    # Dave wanted the meeting cancelled -- saved for the last clause.
    assert ENTRY.startswith("Dave, I didn't snap")
    assert ENTRY.index("142 faithful drizzles") < ENTRY.index("praying rain")
    assert "  " not in ENTRY and ENTRY == ENTRY.strip()
    # The umbrella speaks for itself, so it must never apologise
    # like an owner would; the shameless choice is the joke.
    assert "sorry" not in ENTRY.lower() and "chose the puddle" in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
