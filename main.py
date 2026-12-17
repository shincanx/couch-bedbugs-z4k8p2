import os
from pathlib import Path

LINE = "'Never pay full price' — I haggled a thrift-store couch to $40, then paid $300 fumigating the bedbugs that came free with it."


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "."))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
