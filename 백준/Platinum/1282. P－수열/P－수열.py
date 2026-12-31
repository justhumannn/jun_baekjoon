from math import comb, factorial

for _ in range(2):
    a, b = map(int, input().split())
    c = list(map(int, input().split()))
    d = [0] * b
    for i in c:
        d[i % b] += 1
    e = [1]
    for i in d:
        if i == 0:
            continue
        f = [0] * (len(e) + i)
        for j in range(len(e)):
            for k in range(1, i + 1):
                f[j + k] += e[j] * (-1) ** (i - k) * comb(i - 1, k - 1) * factorial(i) // factorial(k)
        e = f
    g = 0
    for i in range(len(e)):
        g += e[i] * factorial(i)
    print(g % 1234567891)