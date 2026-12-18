import os
from contextlib import contextmanager
from pathlib import Path
from tempfile import TemporaryDirectory


@contextmanager
def draft_report(path):
    path = Path(path)
    with TemporaryDirectory(dir=str(path.parent)) as tmp:
        draft = Path(tmp) / path.name
        with draft.open("w", encoding="utf-8") as file:
            yield file
        os.replace(draft, path)


def demo():
    Path("report.txt").write_text("Старая версия\n", encoding="utf-8")

    saved_name = None
    try:
        with draft_report("report.txt") as file:
            saved_name = file.name
            file.write("Только начало...")
            raise ValueError("писарь ушёл на обед")
    except ValueError:
        pass

    print(repr(Path("report.txt").read_text(encoding="utf-8")))
    print(file.closed)
    print(not Path(saved_name).parent.exists())

    with draft_report("report.txt") as file:
        file.write("Новый отчёт\n")
    print(repr(Path("report.txt").read_text(encoding="utf-8")))


if __name__ == "__main__":
    demo()