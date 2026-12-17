"""Write one cold brew concentrate recipe, at most 180 characters."""

import os

RECIPE = (
    "Stir 90g fresh coarse-ground coffee (like raw sugar) + 720g cold "
    "filtered water (1:8) in a jar. Cover, steep 16h at room temp. "
    "Filter slowly, never squeeze. Dilute 1:1 over ice."
)


def main():
    # The bounty caps what the program writes at 180 characters,
    # so guard the whole file, trailing newline included.
    text = RECIPE + "\n"
    assert len(text) <= 180, len(text)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "output.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
