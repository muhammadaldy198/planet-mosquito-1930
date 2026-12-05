from pathlib import Path
# Deterministic output: the same single patch note on every run.

ENTRY = "Regression: mosquitoes now find the one ankle you missed, with 100% coverage of the other 99%."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
