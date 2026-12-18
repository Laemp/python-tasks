from itertools import islice

def loot_stream(items):
    if len(items) == 0:
        raise ValueError()
    number = 1
    while True:
        for item in items:
            yield (number, item)
            number += 1

g = loot_stream(("меч", "утка"))
print(list(islice(g, 5)))
print(next(g))