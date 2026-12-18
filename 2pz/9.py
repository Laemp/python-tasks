def piggy_bank(start=0):
    if start < 0:
        raise ValueError()
    balance = start
    while True:
        incoming = yield balance
        if incoming is None:
            continue
        if incoming == "stop":
            return balance
        if balance + incoming < 0:
            continue
        balance += incoming


bank = piggy_bank(5)
print(next(bank))
print(bank.send(10))
print(bank.send(-20))
print(bank.send(-4))
print(next(bank))

try:
    bank.send("stop")
    assert False, "ожидался StopIteration"
except StopIteration as exc:
    assert exc.value == 11

print(next(bank, "закрыто"))