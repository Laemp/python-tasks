import os
import tempfile
from contextlib import closing


def clean_lines(path):
    with open(path, encoding="utf-8") as source:
        for line in source:
            stripped = line.strip()
            if stripped:
                yield stripped


def first_line(path):
    with closing(clean_lines(path)) as stream:
        for line in stream:
            return line
    return None


tmpdir = tempfile.mkdtemp()

def write(name, text):
    p = os.path.join(tmpdir, name)
    with open(p, "w", encoding="utf-8") as f:
        f.write(text)
    return p

p = write("clues.txt", "  утка \n\nследов нет\n")
print(list(clean_lines(p)))
print(first_line(p))
os.remove(p)