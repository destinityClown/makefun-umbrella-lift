import os

ENTRY = "I flipped because for three years you pushed every elevator button with my tip, and today I finally pushed back."


def main() -> None:
    # One sentence, 112 characters, under the 200-character cap.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
