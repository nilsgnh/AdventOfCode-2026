with open("input.txt", "r") as f:
    data = [line.strip() for line in f.readlines()]

delta = 1
breite = len(data[0])
laenge = len(data)
res1 = res2 = 0

for delta in range(1, min(breite, laenge)):
    for i in range(laenge - delta):
        for j in range(breite - delta):
            for k in range(0, delta):
                if (data[i][j + k] == '#'
                    and data[i + k][j + delta] == '#'
                    and data[i + delta][j + delta - k] == '#'
                    and data[i + delta - k][j] == '#'):
                    if k == 0:
                        res1 += 1
                    res2 += 1

print(f"Part 1: {res1}")
print(f"Part 2: {res2}")