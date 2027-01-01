"""Write the series-so-far text (Fresh Start, Buried, episode 1) word for word."""

import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))


def main() -> None:
    out_dir = "/output" if os.access("/output", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(os.path.join(HERE, "entry.txt"), os.path.join(out_dir, "entry.txt"))
    with open(os.path.join(HERE, "entry.txt"), encoding="utf-8") as f:
        print(f.read())


if __name__ == "__main__":
    main()
