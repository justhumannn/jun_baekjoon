t = int(input())
for i in range(t):
    a, b, c, d = map(int, input().split())
    n = int(input())
    k = 0
    for j in range(n):
        x, y, r = map(int, input().split())
        p = (a - x) ** 2 + (b - y) ** 2 < r * r
        q = (c - x) ** 2 + (d - y) ** 2 < r * r
        if p != q:
            k += 1
    print(k)