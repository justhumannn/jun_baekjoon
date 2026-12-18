import sys, math, random, heapq
input = sys.stdin.readline

a, b = map(int, input().split())
c = [tuple(map(int, input().split())) for _ in range(a)]
rr = b * b
pos = {p: i for i, p in enumerate(c)}
L = 85
P = 10 ** L
S = 10 ** 70

def mec(pts):
    m = len(pts)
    xi = [p[0] for p in pts]
    yi = [p[1] for p in pts]
    xf = [float(v) for v in xi]
    yf = [float(v) for v in yi]
    st = [0, 0, 1, 0, 0.0, 0.0, 0.0]

    def setc(X, Y, D, Q):
        if D < 0:
            X, Y, D = -X, -Y, -D
        st[0] = X; st[1] = Y; st[2] = D; st[3] = Q
        st[4] = X / D; st[5] = Y / D; st[6] = Q / (D * D)

    def fo(lo, hi):
        X, Y, D, Q, cx, cy, R2 = st
        tol = R2 * 1e-12 + 16
        lt = R2 - tol
        ht = R2 + tol
        for k in range(lo, hi):
            dx = xf[k] - cx
            dy = yf[k] - cy
            d2 = dx * dx + dy * dy
            if d2 > lt:
                if d2 > ht:
                    return k
                ex = xi[k] * D - X
                ey = yi[k] * D - Y
                if ex * ex + ey * ey > Q:
                    return k
        return -1

    def c3(i, j, k):
        ax, ay = xi[i], yi[i]
        bx, by = xi[j] - ax, yi[j] - ay
        qx, qy = xi[k] - ax, yi[k] - ay
        d = 2 * (bx * qy - by * qx)
        B2 = bx * bx + by * by
        C2 = qx * qx + qy * qy
        ux = qy * B2 - by * C2
        uy = bx * C2 - qx * B2
        setc(ax * d + ux, ay * d + uy, d, ux * ux + uy * uy)

    setc(xi[0], yi[0], 1, 0)
    i = fo(1, m)
    while i != -1:
        setc(xi[i], yi[i], 1, 0)
        j = fo(0, i)
        while j != -1:
            setc(xi[i] + xi[j], yi[i] + yi[j], 2, (xi[i] - xi[j]) ** 2 + (yi[i] - yi[j]) ** 2)
            k = fo(0, j)
            while k != -1:
                c3(i, j, k)
                k = fo(k + 1, j)
            j = fo(j + 1, i)
        i = fo(i + 1, m)
    return st[0], st[1], st[2], st[3]

def fmt(v, l):
    s = '-' if v < 0 else ''
    t = str(abs(v))
    if l == 0:
        return s + t
    t = t.rjust(l + 1, '0')
    ip = t[:-l]
    fp = t[-l:].rstrip('0')
    return s + ip + ('.' + fp if fp else '')

def exact(Xn, D):
    g = math.gcd(Xn, D)
    nn = Xn // g
    dd = D // g
    t = dd
    a2 = b5 = 0
    while t % 2 == 0:
        t //= 2
        a2 += 1
    while t % 5 == 0:
        t //= 5
        b5 += 1
    if t != 1:
        return None
    k = max(a2, b5)
    return fmt(nn * 10 ** k // dd, k)

def vals(X, Y, D, dx, dy, skip):
    A = dx * dx + dy * dy
    R = rr * D * D
    S2 = S * S
    res = []
    isq = math.isqrt
    for idx, (x, y) in enumerate(c):
        if idx == skip:
            continue
        ux = X - D * x
        uy = Y - D * y
        du = dx * ux + dy * uy
        disc = du * du - A * (ux * ux + uy * uy - R)
        res.append((isq(disc * S2) - du * S, idx))
    return res

def build(X, Y, D, dx, dy, v):
    A = dx * dx + dy * dy
    den = D * A * S
    nx = (X * A * S + v * dx) * P
    ny = (Y * A * S + v * dy) * P
    return (2 * nx + den) // (2 * den), (2 * ny + den) // (2 * den)

def check(cx, cy):
    R = rr * P * P
    outs = -1
    for idx, (x, y) in enumerate(c):
        ex = x * P - cx
        ey = y * P - cy
        if ex * ex + ey * ey > R:
            if outs != -1:
                return -1
            outs = idx
    return outs

def done(res, cx, cy):
    print(c[res][0], c[res][1])
    print(fmt(cx, L), fmt(cy, L))
    sys.exit(0)

pts = c[:]
random.shuffle(pts)
X, Y, D, Q = mec(pts)

if Q < rr * D * D:
    dirs = [(1, 0), (0, 1), (1, 1), (1, -1), (2, 1), (1, 2), (2, -1), (1, -2)]
    for _ in range(30):
        dirs.append((random.randint(-1000, 1000), random.randint(-1000, 1000)))
    for dx, dy in dirs:
        if dx == 0 and dy == 0:
            continue
        vs = vals(X, Y, D, dx, dy, -1)
        (v1, i1), (v2, i2) = heapq.nsmallest(2, vs)
        if v2 - v1 < 4:
            continue
        v = (v1 + v2) // 2
        cx, cy = build(X, Y, D, dx, dy, v)
        res = check(cx, cy)
        if res != -1:
            done(res, cx, cy)
    print(-1)
    sys.exit(0)

bnd = []
for (x, y) in c:
    wx = x * D - X
    wy = y * D - Y
    if wx * wx + wy * wy == Q:
        bnd.append((math.atan2(wy, wx), wx, wy, (x, y)))
cand = []
if len(bnd) <= 2:
    cand = [t[3] for t in bnd]
else:
    bnd.sort()
    k = len(bnd)
    for i in range(k):
        pa = bnd[i - 1]
        pb = bnd[(i + 1) % k]
        if pa[1] * pb[2] - pa[2] * pb[1] < 0:
            cand.append(bnd[i][3])

for p in cand:
    pidx = pos[p]
    others = [q for q in pts if q != p]
    X2, Y2, D2, Q2 = mec(others)
    R2 = rr * D2 * D2
    if Q2 > R2:
        continue
    if Q2 == R2:
        ex = p[0] * D2 - X2
        ey = p[1] * D2 - Y2
        if ex * ex + ey * ey <= R2:
            continue
        sx = exact(X2, D2)
        sy = exact(Y2, D2)
        if sx is None or sy is None:
            continue
        print(p[0], p[1])
        print(sx, sy)
        sys.exit(0)
    dx = X2 - D2 * p[0]
    dy = Y2 - D2 * p[1]
    g = math.gcd(dx, dy)
    dx //= g
    dy //= g
    vs = vals(X2, Y2, D2, dx, dy, pidx)
    T = min(vs)[0]
    for div in (2, 4, 8, 16):
        v = T // div
        cx, cy = build(X2, Y2, D2, dx, dy, v)
        res = check(cx, cy)
        if res != -1:
            done(res, cx, cy)

print(-1)