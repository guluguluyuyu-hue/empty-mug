#!/usr/bin/env python3
"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single witty text message from an empty desk mug begging its
owner for an afternoon refill at 3 PM to /output/entry.txt.

The entry is one clean joke told in the mug's own voice: a petty,
specific grievance (the "just one sip" at 10:40 that emptied it), a
dramatic escalation (the coaster staging an intervention), and the
punchline saved for the last words -- the mug threatening to retire
as a judgmental pen holder.
"""

from pathlib import Path

ENTRY = (
    "3 PM. Empty since your 'just one sip' at 10:40, and now the coaster "
    "is staging an intervention. Refill me, or I retire as a judgmental "
    "pen holder."
)

OUTPUT_PATH = Path("/output/entry.txt")
MAX_CHARS = 160


def self_check(text: str) -> None:
    """Fail loudly if the entry breaks any rule of the competition."""
    # Length: the gate accepts 1 to 160 characters.
    assert 1 <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, must be 1..{MAX_CHARS}"
    )
    # Not only white space, and no padding at either end.
    assert text.strip(), "entry must not be only white space"
    assert text == text.strip(), "entry must not start or end with a space"
    # Exactly one line: no newline, carriage return, or tab anywhere.
    assert "\n" not in text and "\r" not in text, "entry must be one line"
    assert "\t" not in text, "entry must not contain tabs"
    # Printable ASCII only, so the text reads cleanly on any phone.
    assert all(32 <= ord(ch) <= 126 for ch in text), (
        "entry must be printable ASCII"
    )
    # Tidy spacing: single spaces between words, none before punctuation.
    assert "  " not in text, "entry must not contain double spaces"
    for mark in ".,!?;:":
        assert f" {mark}" not in text, f"space before {mark!r} in entry"
    # Balanced quotation marks around the owner's fatal sip.
    assert text.count("'") % 2 == 0, "unbalanced single quotes in entry"
    # A finished sentence, ending on the punchline.
    assert text.endswith("."), "entry should end with a full stop"
    # On subject: an empty mug, at 3 PM, begging for a refill.
    lowered = text.lower()
    for needle in ("3 pm", "empty", "refill"):
        assert needle in lowered, f"entry is missing {needle!r}"


def main() -> None:
    self_check(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    # Write the text exactly as judged: no trailing newline added.
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    # Read it back and prove the file on disk is the entry we checked.
    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == ENTRY, "read-back does not match the entry text"
    self_check(written)
    assert len(written.encode("utf-8")) == len(ENTRY), (
        "entry should be one byte per character (plain ASCII)"
    )
    print(f"Wrote {len(ENTRY)} characters to {OUTPUT_PATH}")
    print(ENTRY)


if __name__ == "__main__":
    main()
