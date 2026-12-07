from itertools import combinations
import math

t = int(input())
for i in range(t):
    n = int(input())
    x = []
    y = []
    for j in range(n):
        a, b = map(int, input().split())
        x.append(a)
        y.append(b)
    s = sum(x)
    u = sum(y)
    r = float('inf')
    for c in combinations(range(1, n), n // 2 - 1):
        p = x[0]
        q = y[0]
        for k in c:
            p += x[k]
            q += y[k]
        d = (s - 2 * p) ** 2 + (u - 2 * q) ** 2
        if d < r:
            r = d
    print("%.12f" % math.sqrt(r))