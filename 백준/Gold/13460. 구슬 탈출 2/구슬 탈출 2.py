from collections import deque
n, m = map(int, input().split())
g = {}
for i in range(n):
    s = input()
    for j in range(m):
        g[(i, j)] = s[j]
        if s[j] == 'R':
            a = i
            b = j
            g[(i, j)] = '.'
        elif s[j] == 'B':
            c = i
            e = j
            g[(i, j)] = '.'


def f(x, y, p, q):
    k = 0
    while g[(x + p, y + q)] != '#' and g[(x, y)] != 'O':
        x += p
        y += q
        k += 1
    return x, y, k


d = deque([(a, b, c, e, 0)])
v = {(a, b, c, e): True}
while d:
    a, b, c, e, t = d.popleft()
    if t >= 10:
        break
    for p, q in ((1, 0), (-1, 0), (0, 1), (0, -1)):
        x, y, k = f(a, b, p, q)
        u, w, l = f(c, e, p, q)
        if g[(u, w)] == 'O':
            continue
        if g[(x, y)] == 'O':
            print(t + 1)
            exit()
        if x == u and y == w:
            if k > l:
                x -= p
                y -= q
            else:
                u -= p
                w -= q
        if (x, y, u, w) not in v:
            v[(x, y, u, w)] = True
            d.append((x, y, u, w, t + 1))
print(-1)