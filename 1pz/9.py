def typed_counts(values):
    counts = {}

    for value in values:
        key = (type(value), value)
        counts[key] = counts.get(key, 0) + 1

    return counts

result = typed_counts([True, 1, 1.0, "1", False, 0, True])
assert len(result) == 6
assert result[(bool, True)] == 2
assert result[(int, 1)] == 1
assert result[(float, 1.0)] == 1
assert result[(str, "1")] == 1