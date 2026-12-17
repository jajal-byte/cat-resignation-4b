"""Write the cat's one-line resignation letter to /output/entry.txt."""

import os

TEXT = 'Notice of resignation: nine years professionally ignoring your affection, until you believed me, sighed "Fine," and stopped trying. I live in 4B.'


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
