a = int(input())
b = [list(map(int, input().split())) for _ in range(a)]
c = int(input())
b.sort(reverse=True)
d = sum(i for i, j in b)
e = sum(j for i, j in b)
f = {c: 0}
g = 0

for i, j in b:
    h = {}
    for k in f:
        if d <= k:
            g = max(g, f[k] + e)
            continue
        h[k] = max(h.get(k, 0), f[k])
        if i <= k:
            h[k - i] = max(h.get(k - i, 0), f[k] + j)
    d -= i
    e -= j
    f = h

print(max([g] + list(f.values())))