a = [input() for _ in range(8)]
b = 0
for c in range(8):
    for d in range(8):
        if (c + d) % 2 == 0 and a[c][d] == 'F':
            b += 1
print(b)