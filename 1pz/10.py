def raid_audit(alpha, beta, required):
    both = frozenset(alpha & beta)
    only_one = frozenset(alpha ^ beta)
    missing = frozenset(required - (alpha | beta))

    return both, only_one, missing

result = raid_audit(
    {"танк", "маг"},
    {"маг", "лекарь"},
    {"танк", "лекарь", "бард"},
)
assert result == (
    frozenset({"маг"}),
    frozenset({"танк", "лекарь"}),
    frozenset({"бард"}),
)
cache = {result: "состав проверен"}