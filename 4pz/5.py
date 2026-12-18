from contextlib import ExitStack
from pathlib import Path


def merge_scrolls(paths, destination):
    with ExitStack() as stack:
        inputs = [
            stack.enter_context(open(path, encoding="utf-8"))
            for path in paths
        ]
        out = stack.enter_context(open(destination, "w", encoding="utf-8"))
        for file in inputs:
            out.write(file.read())


def demo():
    Path("a.txt").write_text("Меч +1\n", encoding="utf-8")
    Path("b.txt").write_text("Печенье +2\n", encoding="utf-8")
    Path("all.txt").write_text("Вчерашняя сводка\n", encoding="utf-8")

    merge_scrolls(["a.txt", "b.txt"], "all.txt")
    print(Path("all.txt").read_text(encoding="utf-8"), end="")

    merge_scrolls([], "all.txt")
    print(repr(Path("all.txt").read_text(encoding="utf-8")))

    Path("all.txt").write_text("Вчерашняя сводка\n", encoding="utf-8")
    try:
        merge_scrolls(["a.txt", "missing.txt"], "all.txt")
    except FileNotFoundError:
        print("FileNotFoundError")
    print(repr(Path("all.txt").read_text(encoding="utf-8")))


if __name__ == "__main__":
    demo()