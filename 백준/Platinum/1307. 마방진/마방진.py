a = int(input())

if a % 4 == 0:
    c = [[i * a + j + 1 for j in range(a)] for i in range(a)]
    for i in range(a):
        for j in range(a):
            if (i % 4 in (0, 3)) == (j % 4 in (0, 3)):
                c[i][j] = a * a + 1 - c[i][j]
else:
    b = a if a % 2 else a // 2
    c = [[(i + j + 1 + b // 2) % b * b + (i + j * 2 + 1) % b + 1 for j in range(b)] for i in range(b)]
    if a % 2 == 0:
        d = [[0] * a for _ in range(a)]
        for i in range(b):
            for j in range(b):
                d[i][j] = c[i][j]
                d[i + b][j + b] = c[i][j] + b * b
                d[i][j + b] = c[i][j] + b * b * 2
                d[i + b][j] = c[i][j] + b * b * 3
        for i in range(b):
            for j in range(a):
                if i == b // 2 and 1 <= j <= a // 4 or i != b // 2 and j < a // 4 or j > a - a // 4:
                    d[i][j], d[i + b][j] = d[i + b][j], d[i][j]
        c = d

for i in c:
    print(*i)