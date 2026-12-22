a = int(input())
b = [0] * 45001
b[1] = 1
for i in range(1, 45001):
    if b[i]:
        for j in range(i + i, 45001, i):
            b[j] -= b[i]

c, d = 1, 2 * a
while c < d:
    e = (c + d) // 2
    if sum(b[i] * (e // (i * i)) for i in range(1, int(e ** 0.5) + 1)) < a:
        c = e + 1
    else:
        d = e
print(c)