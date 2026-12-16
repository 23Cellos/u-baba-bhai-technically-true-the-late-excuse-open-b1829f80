from pathlib import Path

ENTRY = (
    "Sorry I'm late — the train doors kept reopening for a man balancing a tray "
    "of twelve coffees. Door three took me hostage."
)


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY, encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
