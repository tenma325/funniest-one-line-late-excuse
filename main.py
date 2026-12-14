"""A late excuse compressed into a single laugh.

Being late is usually explained with tired, familiar
reasons, so the trick here is to swap apology for image:
one polite elevator, one invisible passenger, and a
delay nobody in the cabin can argue with out loud.
The humour grows from manners taken far too seriously.
A machine that will not close its doors on a ghost also
will not move until etiquette has been fully satisfied,
and that stubborn courtesy traps everyone for longer.
Ending on which floor a haunting belongs turns a small
hold-up into an unsolvable, bureaucratic mystery.
That final uncertainty is the punchline I protected:
no extra explanation, no second sentence, just the wait.
"""

from pathlib import Path

ENTRY = "Sorry I'm late — the elevator held the door for a ghost, then made us all wait while it decided which floor the haunting was on."


def late_excuse_stays_one_sentence(text: str) -> bool:
    """Check the entry is one sentence inside the cap.

    The bounty wants a single sentence of at most 160
    characters, so there must be no newline, exactly one
    sentence-ending full stop, and the words elevator,
    ghost and haunting all present to carry the joke.
    """
    return (
        "\n" not in text
        and len(text) <= 160
        and text.count(".") == 1
        and "elevator" in text
        and "ghost" in text
        and "haunting" in text
    )


def entry_character_count() -> int:
    """Length of the bare entry, kept for the cap check."""
    return len(ENTRY)


def late_excuse_signature() -> str:
    """Return a compact signature built from the entry itself.

    The signature mixes the character length with the word
    count, so a quick glance can tell whether the one-liner
    still has the same shape without printing it in full.
    The prefix marks it as belonging to this late excuse.
    """
    words = ENTRY.replace("—", " ").split()
    return f"late-excuse:{len(ENTRY)}chars:{len(words)}words"


def main() -> None:
    assert late_excuse_stays_one_sentence(ENTRY), "entry must be one sentence within 160 characters"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    # Write exactly the entry plus a trailing newline for the checker.
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
