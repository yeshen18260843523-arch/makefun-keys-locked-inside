"""A tiny stage door for keys that have gone method-acting indoors."""

from pathlib import Path

REHEARSAL_LINE = (
    "My keys locked themselves inside for a secret rehearsal as burglar "
    "alarms, and now they won't come out without applause, rent, and ransom."
)
CURTAIN_CALL_WORDS = ("rehearsal", "applause", "ransom")
MIN_CHARS = 110
MAX_CHARS = 160
ENTRY_PATH = Path("/output/entry.txt")


def check_the_excuse(line: str) -> str:
    """Validate the one-sentence excuse before it goes on stage."""
    cleaned = line.strip()
    if not cleaned:
        raise ValueError("the excuse cannot be an empty stage")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("the excuse must stay on one line")
    if not (MIN_CHARS <= len(cleaned) <= MAX_CHARS):
        raise ValueError(f"length {len(cleaned)} outside {MIN_CHARS}-{MAX_CHARS}")
    if cleaned.count(".") != 1 or not cleaned.endswith("."):
        raise ValueError("exactly one full stop, at the very end")
    lowered = cleaned.lower()
    for word in CURTAIN_CALL_WORDS:
        if word not in lowered:
            raise ValueError(f"missing curtain-call word: {word}")
    if "keys" not in lowered or "locked" not in lowered:
        raise ValueError("the keys must lock themselves in, visibly")
    # Guard: the burglar-alarm rehearsal must escalate to a ransom demand,
    # in that order, or the punchline collapses into a plain lockout.
    if lowered.index("burglar alarms") > lowered.index("ransom"):
        raise ValueError("rehearsal must come before the ransom demand")
    if "applause, rent, and ransom" not in lowered:
        raise ValueError("the captors must demand applause, rent, and ransom")
    return cleaned


def deliver_to_stage_door(line: str, destination: Path = ENTRY_PATH) -> Path:
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    return destination


def main() -> None:
    excuse = check_the_excuse(REHEARSAL_LINE)
    deliver_to_stage_door(excuse)
    print(excuse)


if __name__ == "__main__":
    main()
