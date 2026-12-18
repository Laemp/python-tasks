import os
import stat
from pathlib import Path


def rename_batch(root, apply=False):
    root = Path(root)
    plan = []

    for path in sorted(root.iterdir(), key=lambda p: p.name):
        if path.suffix.lower() != ".lap" or path.name.startswith("pedal-"):
            continue

        if stat.S_ISREG(path.lstat().st_mode):
            plan.append((path.name, "pedal-" + path.name))

    for _, new_name in plan:
        if os.path.lexists(root / new_name):
            raise FileExistsError(f"Имя уже занято: {new_name}")

    if apply:
        for old_name, new_name in plan:
            (root / old_name).rename(root / new_name)

    return plan


if __name__ == "__main__":
    print(rename_batch("in_4"))
    print(rename_batch("in_4", apply=True))
    print(rename_batch("in_4"))