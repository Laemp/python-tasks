from contextlib import contextmanager


@contextmanager
def temporary_settings(settings, **changes):
    saved = {}
    for key, value in changes.items():
        saved[key] = (key in settings, settings.get(key))
        settings[key] = value
    try:
        yield settings
    finally:
        for key, (existed, old_value) in saved.items():
            if existed:
                settings[key] = old_value
            else:
                settings.pop(key, None)


def demo():
    settings = {"sound": 70, "mode": "normal"}

    with temporary_settings(settings, sound=0, invisible=True) as active:
        assert active is settings
        assert settings["sound"] == 0
        assert settings["invisible"] is True
        settings["coins"] = 10

    assert settings == {"sound": 70, "mode": "normal", "coins": 10}

    settings = {"sound": 70}
    with temporary_settings(settings, sound=0):
        assert settings["sound"] == 0
        with temporary_settings(settings, sound=10):
            assert settings["sound"] == 10
        assert settings["sound"] == 0
    assert settings["sound"] == 70

    settings = {"sound": 70}
    try:
        with temporary_settings(settings, sound=0):
            assert settings["sound"] == 0
            raise ValueError("ой")
    except ValueError:
        pass
    assert settings["sound"] == 70


if __name__ == "__main__":
    demo()