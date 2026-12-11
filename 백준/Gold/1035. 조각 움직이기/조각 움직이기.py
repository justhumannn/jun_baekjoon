from itertools import combinations, permutations

a=[input() for _ in range(5)]
b=[(i,j) for i in range(5) for j in range(5) if a[i][j]=='*']
c=len(b)
d=10**9
for e in combinations(range(25),c):
    f=set(e)
    g=[e[0]]
    h={e[0]}
    while g:
        x=g.pop()
        for y in (x-5,x+5,x-1 if x%5 else -1,x+1 if x%5<4 else -1):
            if y in f and y not in h:
                h.add(y)
                g.append(y)
    if len(h)<c:
        continue
    for p in permutations(e):
        s=sum(abs(b[i][0]-p[i]//5)+abs(b[i][1]-p[i]%5) for i in range(c))
        if s<d:
            d=s
print(d)