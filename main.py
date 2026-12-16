from pathlib import Path

ENTRY = (
    "Sorry I'm late — the train doors kept reopening for a man balancing a tray "
    "of twelve coffees. Door three took me hostage."
)


def _validate_entry() -> None:
    if not (1 <= len(ENTRY) <= 180 and ENTRY.strip() and "\n" not in ENTRY and "\r" not in ENTRY):
        raise ValueError("ENTRY must be a single non-empty line of 1 to 180 characters")


def main() -> None:
    _validate_entry()
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
