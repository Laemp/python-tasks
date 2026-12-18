import os
import stat
from pathlib import Path


def fail(error):
    raise error


def by_section(root):
    root = Path(root)

    if stat.S_ISLNK(root.lstat().st_mode):
        return {}

    result = {}

    for folder, dirs, files in os.walk(root, topdown=True, onerror=fail, followlinks=False):
        folder = Path(folder)
        dirs[:] = [name for name in dirs if name != "warmup"]

        relative = folder.relative_to(root)
        section = relative.parts[0] if relative.parts else "."

        for name in files:
            path = folder / name

            if path.suffix.lower() == ".lap" and stat.S_ISREG(path.lstat().st_mode):
                result[section] = result.get(section, 0) + 1

    return result


if __name__ == "__main__":
    print(by_section("in_2"))