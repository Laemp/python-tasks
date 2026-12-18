from pathlib import PurePosixPath


def parse_id(path):
    p = PurePosixPath(path)

    if p.is_absolute() or p.suffix.lower() != ".lap":
        raise ValueError("Некорректный путь")

    label, separator, number = p.stem.rpartition("-")

    if not separator or not label or not number.isascii() or not number.isdecimal():
        raise ValueError("Некорректное имя файла")

    number = int(number)

    if number == 0:
        raise ValueError("Номер должен быть больше нуля")

    return label, number

print(parse_id("stages/north-pedal-007.lap"))
print(parse_id("pedal-000.lap"))