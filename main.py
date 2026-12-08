"""Write one original one-line joke (no trailing newline) for make.fun."""

from pathlib import Path

JOKE = "AI has read every book ever written, yet still asks me to click traffic lights to prove I'm the human one."


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(JOKE, encoding="utf-8")


if __name__ == "__main__":
    main()
