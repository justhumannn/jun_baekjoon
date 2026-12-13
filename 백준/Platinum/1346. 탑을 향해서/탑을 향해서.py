a,b=map(int,input().split())
c=[tuple(map(int,input().split())) for _ in range(a)]
def d(i,j):
    e=max(0,c[j][1]-c[i][1]-c[i][3],c[i][1]-c[j][1]-c[j][3])
    f=c[i][2]-c[j][2]
    return e*e+f*f<=b*b
g=list(range(a))
def h(x):
    while g[x]!=x:
        g[x]=g[g[x]]
        x=g[x]
    return x
for i in range(a):
    for j in range(a):
        if c[i][2]==c[j][2] and d(i,j):
            g[h(i)]=h(j)
k={}
for i in range(a):
    k.setdefault(h(i),[]).append(i)
l=sorted(k,key=lambda x:c[x][2])
m={}
for p in l:
    q=sum(c[i][0] for i in k[p])
    r=-1
    if c[p][2]<=b:
        r=0
    for s in m:
        if c[s][2]<c[p][2] and m[s]>r and any(d(i,j) for i in k[s] for j in k[p]):
            r=m[s]
    m[p]=q+r if r>=0 else -1
print(max([0]+list(m.values())))