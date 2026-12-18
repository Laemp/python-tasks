class CryMeta(type):
    def __new__(mcls, name, bases, namespace, **kwargs):
        if "abstract" in namespace:
            if not isinstance(namespace["abstract"], bool):
                raise TypeError()

        if namespace.get("abstract") is True:
            return super().__new__(mcls, name, bases, namespace, **kwargs)

        if "battle_cry" not in namespace:
            raise TypeError()

        battle_cry = namespace["battle_cry"]

        if not isinstance(battle_cry, str) or not battle_cry.strip():
            raise TypeError()

        return super().__new__(mcls, name, bases, namespace, **kwargs)


class Boss(metaclass=CryMeta):
    abstract = True

class Dragon(Boss):
    battle_cry = "Верните мои дедлайны!"

class Silent(Dragon):
    pass

assert type(Dragon) is CryMeta
assert type(Dragon()) is Dragon