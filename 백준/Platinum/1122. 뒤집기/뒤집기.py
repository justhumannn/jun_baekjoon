a, b, c = map(int, input().split())

for d in range(a + b + 1):
    if d * c < a or (d * c - a) % 2:
        continue
    if d % 2:
        if d * c <= a * d + b * (d - 1):
            print(d)
            break
    else:
        if d * c <= a * (d - 1) + b * d:
            print(d)
            break
else:
    print(-1)