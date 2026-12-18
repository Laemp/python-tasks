def parse_alert(line):
    parts = line.split()
    if len(parts) != 2:
        return None
    level, raw = parts
    if level != "ALERT":
        return None
    try:
        value = int(raw)
    except ValueError:
        return None
    if value < 0:
        return None
    return value

def first_alerts(lines, limit):
    if limit < 0:
        raise ValueError()
    if limit == 0:
        return
    found = 0
    for line in lines:
        ms = parse_alert(line)
        if ms is None or ms < 100:
            continue
        yield ms
        found += 1
        if found == limit:
            return

source = iter(["INFO 999", "ALERT ???", "ALERT 80", "ALERT 140", "ALERT 210", "ALERT 999"])
print(list(first_alerts(source, 2)))
print(next(source))
print(parse_alert("ALERT 0"))
print(parse_alert("ALERT -5"))