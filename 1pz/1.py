from copy import deepcopy

def clone_inventory(items):
    return deepcopy(items)

bag = ["меч"]
copy = clone_inventory(bag)
copy.append("утка")
print(bag == ["меч"])
print(copy == ["меч", "утка"])
print(copy is not bag)