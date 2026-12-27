a, b = map(int, input().split())
c = 0
d = 1

while d <= min(a, b):
    e = min(a, b // (b // d))
    c += (b // d) * (d + e) * (e - d + 1) // 2
    d = e + 1

print(a * b - c)