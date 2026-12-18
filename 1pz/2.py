def boss_settings(config):

    default = {"hp": 100, "nickname": "Гоблин", "friendly_fire": True}
    new_config = {}

    if config.get("hp") is None or "hp" not in config:
        new_config["hp"] = default["hp"]

    if config.get("nickname") is None or "nickname" not in config:
        new_config["nickname"] = default["nickname"]

    if config.get("friendly_fire") is None or "friendly_fire" not in config:
        new_config["friendly_fire"] = default["friendly_fire"]

    print(new_config.keys(), new_config, sep="\n")

boss_settings({"hp": None, "debug": 42})