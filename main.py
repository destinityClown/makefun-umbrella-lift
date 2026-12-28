import os

ENTRY = "I flipped because Ben spent 40 schoolyard recesses jabbing me into puddles while you filmed from dry land, and today I finally waved the white canopy."


def main() -> None:
    # Champion entry, stable across 3 iteration rounds: 150 characters, one sentence.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
