"""The funniest one-line text from your cat at 3 A.M. -> /output/entry.txt."""

import os

LINE = ("woke up. bowl is 94% full which is basically empty. "
        "also i knocked your keys into your shoe. you're welcome")


def main():
    assert 1 <= len(LINE) <= 120, len(LINE)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8") as sink:
        sink.write(LINE + "\n")
    print(target, len(LINE))


if __name__ == "__main__":
    main()
