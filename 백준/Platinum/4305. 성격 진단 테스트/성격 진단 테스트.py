import sys
sys.setrecursionlimit(10**6)

data = sys.stdin.read().split()
idx = 0
out = []

def dfs1(v):
    visited[v] = True
    for u in adj[v]:
        if not visited[u]:
            dfs1(u)
    order.append(v)

def dfs2(v, comp):
    visited[v] = True
    comp.append(v)
    for u in radj[v]:
        if not visited[u]:
            dfs2(u, comp)

while idx < len(data):
    n = int(data[idx])
    idx += 1
    if n == 0:
        break
    adj = [set() for _ in range(26)]
    radj = [set() for _ in range(26)]
    present = [False] * 26
    for _ in range(n):
        acts = [ord(c) - 65 for c in data[idx:idx+5]]
        ch = ord(data[idx+5]) - 65
        idx += 6
        for a in acts:
            present[a] = True
        present[ch] = True
        for a in acts:
            if a != ch:
                adj[ch].add(a)
                radj[a].add(ch)

    visited = [False] * 26
    order = []
    for i in range(26):
        if present[i] and not visited[i]:
            dfs1(i)

    visited = [False] * 26
    sccs = []
    for v in reversed(order):
        if not visited[v]:
            comp = []
            dfs2(v, comp)
            sccs.append(sorted(comp))
    sccs.sort()
    out.append("\n".join(" ".join(chr(c + 65) for c in comp) for comp in sccs))

print("\n\n".join(out))