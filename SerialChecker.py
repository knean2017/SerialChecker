import sys


def read_schedule():
    ops = []
    t = 0
    for line in sys.stdin:
        line = line.strip()
        if line == "":
            continue
        if line.upper() == "T":
            t += 1
            continue
        time, action = line.split(",")
        action = action.replace(" ", "").upper()
        kind = action[:action.index("(")]
        item = action[action.index("(") + 1:action.index(")")]
        ops.append((int(time), t, kind, item))
    return ops, t


def build_graph(ops, n):
    graph = {}
    for i in range(1, n + 1):
        graph[i] = set()

    # two ops conflict if same item, different transactions and one is a write
    for a in ops:
        for b in ops:
            if a[1] == b[1] or a[3] != b[3]:
                continue
            if a[2] == "READ" and b[2] == "READ":
                continue
            if a[0] < b[0]:
                graph[a[1]].add(b[1])
    return graph


def has_cycle(graph):
    # 0 = not visited, 1 = in current path, 2 = done
    state = {}
    for node in graph:
        state[node] = 0

    def visit(node):
        state[node] = 1
        for nxt in graph[node]:
            if state[nxt] == 1:
                return True
            if state[nxt] == 0 and visit(nxt):
                return True
        state[node] = 2
        return False

    for node in graph:
        if state[node] == 0 and visit(node):
            return True
    return False


ops, n = read_schedule()
graph = build_graph(ops, n)

if has_cycle(graph):
    print(0)
else:
    print(1)
