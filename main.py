import os

ENTRY = (
    "After a full minute, the dots vanished, leaving me holding two cooling "
    "mugs \u2014 I'd made her tea for a reply that never moved in."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
