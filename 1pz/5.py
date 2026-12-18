from unicodedata import normalize

def unique_nicknames(names):
    result = []
    seen = set()

    for name in names:
        name = name.strip()
        name = name.casefold()
        name = normalize("NFC", name)

        if name == "":
            continue

        if name in seen:
            continue

        seen.add(name)
        result.append(name)

    return result

names = [" УТКА ", "утка", "И\u0306ожик", "ЙОЖИК", " "]
print(unique_nicknames(names))

print(unique_nicknames(["Straße", "STRASSE"]))