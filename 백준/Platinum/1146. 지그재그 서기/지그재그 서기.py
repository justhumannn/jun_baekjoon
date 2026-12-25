a = int(input())
b = [1]

for i in range(a):
    c = [0]
    for j in reversed(b):
        c.append((c[-1] + j) % 1000000)
    b = c

if a == 1:
    print(1)
else:
    print(b[-1] * 2 % 1000000)