import io
from contextlib import contextmanager, nullcontext
from pathlib import Path


@contextmanager
def event_log(target):
    if isinstance(target, (str, Path)):
        with open(target, "a", encoding="utf-8") as stream:
            yield stream
    else:
        with nullcontext(target) as stream:
            yield stream


def write_event(target, message):
    with event_log(target) as stream:
        stream.write(message + "\n")


def demo():
    Path("events.txt").write_text("Старт\n", encoding="utf-8")
    write_event("events.txt", "Финиш")
    print(Path("events.txt").read_text(encoding="utf-8"))

    buffer = io.StringIO()
    write_event(buffer, "Кот вошёл в чат")
    assert not buffer.closed
    assert buffer.getvalue() == "Кот вошёл в чат\n"

    with event_log(buffer) as stream:
        assert stream is buffer
        assert not buffer.closed

    try:
        with event_log("events.txt") as f:
            raise ValueError("ой")
    except ValueError:
        pass
    print(f.closed)

    try:
        with event_log(buffer) as s:
            raise ValueError("ой")
    except ValueError:
        pass
    print(s.closed)


if __name__ == "__main__":
    demo()