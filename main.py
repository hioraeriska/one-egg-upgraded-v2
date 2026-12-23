import os
from pathlib import Path

ENTRY = (
    "Whisk 8g white miso into 12g brown butter at 150C, fry one egg "
    "90 seconds, lid 20 seconds: lacy crisp white, custard yolk, "
    "salty-nutty glaze. If miso darkens, pull pan off heat."
)


def check(entry):
    # Brief cap: under 180 chars, plain text, one egg, one topping.
    assert 1 <= len(entry) < 180, len(entry)
    assert "one egg" in entry and "miso" in entry
    assert "\n" not in entry and "http" not in entry and "#" not in entry


def main():
    check(ENTRY)
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
