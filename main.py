from pathlib import Path

LINE = "Bumper, Santa's backup reindeer, beats Rudolph in fog but parallel-parks the sleigh by feel."


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="ascii")
    print(LINE)


if __name__ == "__main__":
    main()
