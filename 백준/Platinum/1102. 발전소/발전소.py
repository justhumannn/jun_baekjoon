import sys
input = sys.stdin.readline

a = int(input())
b = [list(map(int, input().split())) for _ in range(a)]
c = input().strip()
d = int(input())

e = 0
for i in range(a):
    if c[i] == 'Y':
        e |= 1 << i

f = [10**9] * (1 << a)
f[e] = 0
g = 10**9

for i in range(e, 1 << a):
    if f[i] == 10**9:
        continue
    if bin(i).count('1') >= d:
        g = min(g, f[i])
        continue
    h = [b[j] for j in range(a) if i >> j & 1]
    if not h:
        break
    for j in range(a):
        if not i >> j & 1:
            f[i | 1 << j] = min(f[i | 1 << j], f[i] + min([x[j] for x in h]))

print(g if g < 10**9 else -1)