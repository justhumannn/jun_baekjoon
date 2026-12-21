import sys
from array import array

data = array('i', map(int, sys.stdin.buffer.read().split()))
n, m = data[0], data[1]
adj_st = array('i', [0]) * (m * 2 + 2)
radj_st = array('i', [0]) * (m * 2 + 2)

for j in range(2, n * 4 + 2, 4):
    v, sv, w, sw = data[j], data[j + 1], data[j + 2], data[j + 3]
    a = v if sv else v + m
    b = w if sw else w + m
    na = v + m if sv else v
    nb = w + m if sw else w
    adj_st[na + 1] += 1
    radj_st[b + 1] += 1
    adj_st[nb + 1] += 1
    radj_st[a + 1] += 1

for i in range(1, m * 2 + 2):
    adj_st[i] += adj_st[i - 1]
    radj_st[i] += radj_st[i - 1]

adj = array('i', [0]) * (n * 2)
radj = array('i', [0]) * (n * 2)
pos = array('i', adj_st)
rpos = array('i', radj_st)

for j in range(2, n * 4 + 2, 4):
    v, sv, w, sw = data[j], data[j + 1], data[j + 2], data[j + 3]
    a = v if sv else v + m
    b = w if sw else w + m
    na = v + m if sv else v
    nb = w + m if sw else w
    adj[pos[na]] = b
    pos[na] += 1
    radj[rpos[b]] = na
    rpos[b] += 1
    adj[pos[nb]] = a
    pos[nb] += 1
    radj[rpos[a]] = nb
    rpos[a] += 1

del data, pos, rpos

visited = bytearray(m * 2 + 1)
order = array('i')
ptr = array('i', adj_st)
stack = array('i')

for i in range(1, m * 2 + 1):
    if not visited[i]:
        visited[i] = 1
        stack.append(i)
        while stack:
            v = stack[-1]
            idx = ptr[v]
            if idx < adj_st[v + 1]:
                ptr[v] = idx + 1
                u = adj[idx]
                if not visited[u]:
                    visited[u] = 1
                    stack.append(u)
            else:
                stack.pop()
                order.append(v)

del ptr

visited2 = bytearray(m * 2 + 1)
scc_count = 0
comp = array('i', [0]) * (m * 2 + 1)
for v in reversed(order):
    if not visited2[v]:
        scc_count += 1
        visited2[v] = 1
        stack.append(v)
        while stack:
            x = stack.pop()
            comp[x] = scc_count
            for idx in range(radj_st[x], radj_st[x + 1]):
                y = radj[idx]
                if not visited2[y]:
                    visited2[y] = 1
                    stack.append(y)

for k in range(1, m + 1):
    if comp[k] == comp[k + m]:
        print("IMPOSSIBLE")
        break
else:
    sys.stdout.write("\n".join("1" if comp[k] > comp[k + m] else "0" for k in range(1, m + 1)) + "\n")