a = int(input())
b = list(map(int, input().split()))

b1, b2 = 0, 0
counting = 0
seen = set()
while b1 < a:
    while b2 < a and b[b2] not in seen:
        seen.add(b[b2])
        b2 += 1
    counting += b2 - b1
    seen.remove(b[b1])
    b1 += 1
print(counting)