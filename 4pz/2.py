class LabDoor:
    def __init__(self, name, log):
        self.name = name
        self.log = log
        self.is_open = False

    def __enter__(self):
        if self.is_open:
            raise RuntimeError("дверь уже открыта")
        self.is_open = True
        self.log.append(f"open:{self.name}")
        return self

    def __exit__(self, exc_type, exc, tb):
        self.is_open = False
        self.log.append(f"close:{self.name}")
        return False


def demo():
    log = []
    with LabDoor("A", log) as door:
        assert door.is_open
    assert not door.is_open
    assert log == ["open:A", "close:A"]

    log2 = []
    a = LabDoor("A", log2)
    b = LabDoor("B", log2)
    try:
        with a:
            with b:
                raise ValueError("ой")
    except ValueError:
        pass
    assert log2 == ["open:A", "open:B", "close:B", "close:A"]
    assert not a.is_open
    assert not b.is_open

    log3 = []
    a2 = LabDoor("A", log3)
    with a2:
        pass
    with a2:
        pass
    assert log3 == ["open:A", "close:A", "open:A", "close:A"]


if __name__ == "__main__":
    demo()