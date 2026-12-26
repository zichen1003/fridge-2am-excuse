"""The smart fridge's excuse for the empty shelves at 2 AM.

The joke is a conflict of duties: the fridge plainly saw who raided the
snacks, but its loyalty setting will not let it snitch on its owner.
Running the module prints that one line and records it in
``/output/entry.txt`` (with a trailing newline, as a text file should
have).  A fridge that cannot reach ``/output`` should still deliver its
excuse, so a failed write falls back to ``./output/entry.txt`` and, if
even that is impossible, the printed line alone is the entry.  The
contest gate allows 1 to 100 characters in the file, newline included,
so ``validated`` keeps the excuse itself comfortably under that cap.
"""

from pathlib import Path

EXCUSE = "I saw who emptied me at 2 AM, but my loyalty setting forbids snitching on my owner."

MAX_CHARS = 100  # contest gate: /output/entry.txt holds 1..100 characters

JUDGE_PATH = Path("/output/entry.txt")
LOCAL_PATH = Path("output/entry.txt")


def record(excuse: str) -> Path | None:
    """Best-effort save of ``excuse``; return where it landed, if anywhere.

    Unlike a strict writer this never raises for an unwritable output
    directory: the excuse has already been printed, and crashing over
    bookkeeping would only lose the entry entirely.  Each attempt stages
    the text in a temporary sibling and renames it over ``entry.txt``,
    so an interrupted run cannot leave a half-written excuse behind.
    """
    payload = excuse + "\n"
    for path in (JUDGE_PATH, LOCAL_PATH):
        staging = path.with_name(path.name + ".tmp")
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            staging.write_text(payload, encoding="utf-8")
            staging.replace(path)
            # Read back: a destination only counts if the stored payload
            # is exactly the excuse plus its newline, never a truncation.
            if path.read_text(encoding="utf-8") != payload:
                raise OSError(f"read-back mismatch at {path}")
        except OSError:
            staging.unlink(missing_ok=True)
            continue
        return path
    return None


def validated(excuse: str) -> str:
    """Reject anything that is not exactly one printable line in gate.

    The stored payload adds one trailing newline, so the excuse must
    leave room for it: ``len(excuse) + 1`` must not exceed the gate.
    """
    if not excuse.strip() or excuse.strip() != excuse:
        raise ValueError("the excuse must be non-empty and unpadded")
    if len(excuse) + 1 > MAX_CHARS:
        raise ValueError(
            f"excuse plus newline is {len(excuse) + 1} chars, gate is {MAX_CHARS}"
        )
    if any(character in excuse for character in "\r\n"):
        raise ValueError("the excuse must be a single line")
    if not excuse.isprintable():
        raise ValueError("the excuse must contain only printable characters")
    return excuse


def main() -> None:
    excuse = validated(EXCUSE)
    print(excuse)
    record(excuse)


if __name__ == "__main__":
    main()
