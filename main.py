import os

ENTRY = "I flipped because you bought me for five dollars at a gas station and immediately assigned me hurricane duty."


def main() -> None:
    # Revised entry: one sentence, 109 characters, under the 200-character cap.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
