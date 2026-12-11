from pathlib import Path

PREMISE = "It works on my machine"
EXCUSE = (
    "where the timezone is set to 2019, the cache is load-bearing, "
    "and nobody has ever clicked the button twice."
)
ENTRY_TEXT = ", ".join((PREMISE, EXCUSE))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
