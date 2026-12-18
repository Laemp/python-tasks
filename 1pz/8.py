def meme_rating(votes):
    counts = {}

    for meme in votes:
        counts[meme] = counts.get(meme, 0) + 1

    return sorted(counts.items(), key=lambda item: item[1], reverse=True)

print(meme_rating(["утка", "кот", "утка", "гусь", "кот"]))
print(meme_rating(["z", "a"]))
print(meme_rating([]))