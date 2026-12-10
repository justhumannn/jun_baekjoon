import sys
from bisect import bisect_left
input = sys.stdin.buffer.read().split()

n = int(input[0])
q = int(input[1])
d = list(map(int, input[2:2 + n]))
l = [0] * n
r = [0] * n
t = []
for i in range(n):
    k = bisect_left(t, d[i])
    if k == len(t):
        t.append(d[i])
    else:
        t[k] = d[i]
    l[i] = k + 1
t = []
for i in range(n - 1, -1, -1):
    v = -d[i]
    k = bisect_left(t, v)
    if k == len(t):
        t.append(v)
    else:
        t[k] = v
    r[i] = k + 1
a = [str(l[int(x) - 1] + r[int(x) - 1] - 1) for x in input[2 + n:2 + n + q]]
print("\n".join(a))