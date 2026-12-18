def count_coins(path):
    with open(path, encoding="utf-8") as file:
        total = 0
        for line in file:
            if line.strip():
                total += int(line)
        return total


def demo():
    with open("coins.txt", "w", encoding="utf-8") as f:
        f.write("120\n80\n\n50\n")
    print(count_coins("coins.txt"))

    with open("empty.txt", "w", encoding="utf-8") as f:
        pass
    print(count_coins("empty.txt"))

    with open("bad.txt", "w", encoding="utf-8") as f:
        f.write("120\nпотом посчитаю\n50\n")
    try:
        count_coins("bad.txt")
    except ValueError:
        print("ValueError")

    try:
        count_coins("no_such_file.txt")
    except FileNotFoundError:
        print("FileNotFoundError")

    f = open("coins.txt", encoding="utf-8")
    with f:
        pass
    print(f.closed)

    try:
        with open("bad.txt", encoding="utf-8") as f2:
            int("ой")
    except ValueError:
        print("ValueError внутри with")
    print(f2.closed)


if __name__ == "__main__":
    demo()