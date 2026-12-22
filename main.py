"""Write the Christmas tree's one-line complaint to the output directory."""

import os

ENTRY = (
    "This morning: 214 baubles, one glass star and Dad's extension lead, "
    "all hung on me at 12:07 a.m. \u2014 Mum called it 'finished', went to "
    "bed, and left me holding Christmas up alone."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
