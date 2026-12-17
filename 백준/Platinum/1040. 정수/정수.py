import sys

a, b = input().split()
b = int(b)
L = len(a)
def f(S, r):
    o = ''
    for j in range(r):
        m = r - j - 1
        for c in range(10):
            t = S | {c}
            if len(t) <= b and len(t) + m >= b:
                S = t
                o += str(c)
                break
    return o
if len(set(a)) == b:
    print(a)
    sys.exit()
for i in range(L - 1, -1, -1):
    P = set(int(x) for x in a[:i])
    r = L - i - 1
    for d in range(int(a[i]) + 1, 10):
        t = P | {d}
        if len(t) <= b and len(t) + r >= b:
            print(a[:i] + str(d) + f(t, r))
            sys.exit()
n = L + 1
while n < b:
    n += 1
print('1' + f({1}, n - 1))