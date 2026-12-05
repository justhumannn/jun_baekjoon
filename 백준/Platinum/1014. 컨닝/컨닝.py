t = int(input())
for i in range(t):
    n, m = map(int, input().split())
    g = [input().strip() for j in range(n)]
    v = [k for k in range(1 << m) if k & (k << 1) == 0]
    d = {0: 0}
    for r in g:
        b = 0
        for j in range(m):
            if r[j] == 'x':
                b |= 1 << j
        e = {}
        for q in v:
            if q & b:
                continue
            c = bin(q).count('1')
            s = -1
            for p in d:
                if q & (p << 1) == 0 and q & (p >> 1) == 0:
                    if d[p] > s:
                        s = d[p]
            if s >= 0:
                e[q] = s + c
        d = e
    print(max(d.values()))