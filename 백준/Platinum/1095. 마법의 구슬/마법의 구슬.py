a, b, c = map(int, input().split())
d = [True] * (c + 1)
e = [True] * (c + 1)

for i in range(2, c + 1):
    if d[i]:
        for j in range(i * i, c + 1, i):
            d[j] = False
        f = 0
        for j in range(1, 31):
            f += (a + b) // i ** j - a // i ** j - b // i ** j
        for j in range(i ** (f + 1), c + 1, i ** (f + 1)):
            e[j] = False

for i in range(c, 0, -1):
    if e[i]:
        print(i)
        break