"""Instant noodles review their 2am regular, Yelp-style: tired critic, stdlib only, deterministic."""
import os

LINE = "Two stars. He seasoned me with panic, ate standing over the sink, and whispered 'one more episode' to a deadline that was already awake."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
