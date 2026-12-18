def minefield(rows, cols, mines):
    field = [["."] * cols for _ in range(rows)]

    for row, col in mines:
        field[row][col] = "*"

    return field

print(minefield(2, 3, [(0, 1)]))
print(minefield(0, 3, []))
print(minefield(2, 0, []))