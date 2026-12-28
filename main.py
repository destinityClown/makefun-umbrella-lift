import os

ENTRY = "I flipped because you bought me for five dollars at a gas station and assigned me hurricane duty; 'windproof' is a feature, not a suicide pact."


def main() -> None:
    # Final revised entry after pairwise tournament: 143 characters, one sentence.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
