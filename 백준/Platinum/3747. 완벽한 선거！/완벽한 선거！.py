import sys
input = sys.stdin.buffer.read

data = input().split()
p = 0
res = []

def node(x):
    return x if x > 0 else -x + n

while p < len(data):
    n, m = int(data[p]), int(data[p + 1])
    p += 2
    adj = [[] for _ in range(n * 2 + 1)]
    radj = [[] for _ in range(n * 2 + 1)]

    for _ in range(m):
        v, w = int(data[p]), int(data[p + 1])
        p += 2
        a, b = node(v), node(w)
        na, nb = node(-v), node(-w)
        adj[na].append(b)
        radj[b].append(na)
        adj[nb].append(a)
        radj[a].append(nb)

    visited = [False] * (n * 2 + 1)
    order = []

    for i in range(1, n * 2 + 1):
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

    visited2 = [False] * (n * 2 + 1)
    scc_count = 0
    comp = [0] * (n * 2 + 1)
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

    for k in range(1, n + 1):
        if comp[k] == comp[k + n]:
            res.append("0")
            break
    else:
        res.append("1")

print("\n".join(res))