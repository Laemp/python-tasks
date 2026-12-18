from math import isclose

def landing_hits(readings, target):
    result = []

    for index, value in enumerate(readings):
        if isclose(value, target, rel_tol=1e-9, abs_tol=1e-12):
            result.append(index)

    return result

print(landing_hits([0.1 + 0.2, 0.3001, 0.3], 0.3))
print(landing_hits([1e-13, 1e-6], 0.0))
print(landing_hits([1e9 + 0.5, 1e9 + 2.0], 1e9))