import sys
input = sys.stdin.readline

n, m = map(int, input().split())
adj = [[] for _ in range(m * 2 + 1)]
radj = [[] for _ in range(m * 2 + 1)]

def node(x):
    return x if x > 0 else -x + m

for _ in range(n):
    v, w = map(int, input().split())
    a, b = node(v), node(w)
    na, nb = node(-v), node(-w)
    adj[na].append(b)
    radj[b].append(na)
    adj[nb].append(a)
    radj[a].append(nb)

visited = [False] * (m * 2 + 1)
order = []

for i in range(1, m * 2 + 1):
    if not visited[i]:
        stack = [(i, 0)]
        visited[i] = True
        while stack:
            v, idx = stack[-1]
            if idx < len(adj[v]):
                stack[-1] = (v, idx + 1)
                u = adj[v][idx]
                if not visited[u]:
                    visited[u] = True
                    stack.append((u, 0))
            else:
                stack.pop()
                order.append(v)

visited2 = [False] * (m * 2 + 1)
scc_count = 0
comp = [0] * (m * 2 + 1)
for v in reversed(order):
    if not visited2[v]:
        scc_count += 1
        stack = [v]
        visited2[v] = True
        while stack:
            x = stack.pop()
            comp[x] = scc_count
            for y in radj[x]:
                if not visited2[y]:
                    visited2[y] = True
                    stack.append(y)

for k in range(1, m + 1):
    if comp[k] == comp[k + m]:
        print("OTL")
        break
else:
    print("^_^")