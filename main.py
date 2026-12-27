import os

TEXT = (
    "With gratitude: cover your food, wipe any splatter, and spare us "
    "the reheated fish — the microwave remembers everything."
)


def main():
    out_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "/output"
    line = " ".join(TEXT.split())
    assert 1 <= len(line) <= 160
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
