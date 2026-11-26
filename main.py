# Entry point for "The Worst Pizza Topping" make.fun bounty.
# Writes the single-line pitch to entry.txt in the output dir.
import os

LINE = "Our new topping: one frozen onion ring, baked until it thaws halfway — crunchy outside, raw inside, and the only topping that slides off the slice and into your lap."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
