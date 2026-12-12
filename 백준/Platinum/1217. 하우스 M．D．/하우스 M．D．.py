import sys
input = sys.stdin.readline

def node(x):
    return x if x > 0 else n - x

while True:
    m, n = map(int, input().split())
    if n == 0 and m == 0:
        break
    N = 2 * n
    adj = [[] for _ in range(N + 1)]
    radj = [[] for _ in range(N + 1)]

    for _ in range(m):
        v, w = map(int, input().split())
        a, b = node(-v), node(-w)
        na, nb = node(v), node(w)
        adj[na].append(b)
        adj[nb].append(a)
        radj[b].append(na)
        radj[a].append(nb)

    visited = [False] * (N + 1)
    order = []

    for i in range(1, N + 1):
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

    comp = [0] * (N + 1)
    scc_count = 0
    for v in reversed(order):
        if not comp[v]:
            scc_count += 1
            comp[v] = scc_count
            stack = [v]
            while stack:
                x = stack.pop()
                for y in radj[x]:
                    if not comp[y]:
                        comp[y] = scc_count
                        stack.append(y)

    for i in range(1, n + 1):
        if comp[i] == comp[i + n]:
            print(0)
            break
    else:
        print(1)