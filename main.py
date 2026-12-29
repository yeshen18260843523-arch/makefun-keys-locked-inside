"""Porch-side testimony from a ring of keys that clicked the lock shut.

The keys get exactly one sentence to plead their case, so this little
program keeps their statement in one place, checks it stays a single
sentence, and files it where the contest expects to find it.
"""

from pathlib import Path

# The defendants, speaking for themselves. The cat food and the old
# grocery receipt are their whole alibi: to a key, that corner of the
# hallway looks exactly like being home for the night.
KEYS_TESTIMONY = (
    "We only clicked shut because you parked us by the cat food and "
    "Tuesday's grocery receipt, so honestly we thought the evening "
    "shift was over."
)

ENTRY_PATH = Path("/output/entry.txt")


def check_single_sentence(statement: str) -> None:
    """Guard the one-sentence rule with checks that survive ``-O``."""
    endings = sum(statement.count(mark) for mark in ".!?")
    if endings != 1 or not statement.endswith("."):
        raise ValueError("the keys get one sentence, and it ends with a period")
    if not 110 <= len(statement) <= 170:
        raise ValueError("the excuse must stay tight, between 110 and 170 characters")


def deliver_testimony(statement: str) -> str:
    """Write the keys' one sentence to the entry file and echo it."""
    check_single_sentence(statement)
    ENTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    ENTRY_PATH.write_text(statement + "\n", encoding="utf-8")
    print(statement)
    return statement


def main() -> None:
    deliver_testimony(KEYS_TESTIMONY)


if __name__ == "__main__":
    main()
