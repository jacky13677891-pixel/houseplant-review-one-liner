"""Houseplant performance-review one-liner for make.fun."""
import os

# An appraisal note from the plant, in short pieces.
FRAGMENTS = [
    "Annual review: meets expectations on rent, ",
    "below expectations on watering; ",
    "promoted the cactus over me twice ",
    "and called my yellowing 'autumn colors.'",
]
LINE = "".join(FRAGMENTS)
MAX_CHARS = 200


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    if not 1 <= len(LINE) <= MAX_CHARS:
        raise ValueError("houseplant line is outside the character gate")
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
