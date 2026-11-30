import sys
from bisect import insort

a = sys.stdin.read().split()
n = int(a[0])
p = sorted((int(a[1 + 3 * i]), int(a[2 + 3 * i]), int(a[3 + 3 * i])) for i in range(n))
t = sum(z for _, _, z in p)
r = n - 1
for i in range(n):
    for j in range(i, n):
        s = sorted(p[i:j + 1], key = lambda q: q[1])
        m = len(s)
        a = t - sum(q[2] for q in s)
        b = n - m
        if b >= r:
            continue
        w = p[j][0] - p[i][0]
        f = [0]
        for q in s:
            f.append(f[-1] + q[2])
        for k in range(m):
            v = []
            for l in range(k, m):
                insort(v, -s[l][2])
                c = b + m - (l - k + 1)
                if c >= r:
                    continue
                e = 2 *(w + s[l][1] - s[k][1]) - a - f[k] - (f[m] - f[l + 1])
                for g in v:
                    if e <= 0 or c >= r:
                        break
                    e += g
                    c += 1
                if e <= 0 and c < r:
                    r = c
print(r)