import shutil
from pathlib import Path
from tempfile import TemporaryDirectory


def bundle(paths, target):
    paths = [Path(path) for path in paths]
    target = Path(target).absolute()

    names = [path.name for path in paths]
    normalized = {name.casefold() for name in names}

    if len(names) != len(normalized):
        raise ValueError("Найдены файлы с одинаковыми именами")

    with TemporaryDirectory() as folder:
        folder = Path(folder)

        for path in paths:
            shutil.copy2(path, folder / path.name)

        shutil.make_archive(str(target.with_suffix("")), "zip", root_dir=folder)

    return sorted(names)


if __name__ == "__main__":
    paths = ["north/a.lap", "south/b.lap"]
    print(bundle(paths, "set.zip"))