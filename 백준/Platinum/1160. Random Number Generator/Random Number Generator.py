a, b, c, d, e, f = map(int, input().split())

while e:
    if e % 2:
        d = (b * d + c) % a
    c = (b * c + c) % a
    b = b * b % a
    e //= 2

print(d % f)