import heapq

EDGES = [
    ("S", "A", 1),
    ("S", "B", 4),
    ("A", "C", 2),
    ("B", "G", 5),
    ("C", "G", 3),
]
NODES = ["S", "A", "B", "C", "G"]
ESTIMATES = [("S", 5), ("A", 4), ("B", 4), ("C", 2), ("G", 0)]
ACTUAL = [("S", 6), ("A", 5), ("B", 5), ("C", 3), ("G", 0)]


def build_graph(edges, nodes):
    neighbours = {n: [] for n in nodes}
    for a, b, w in edges:
        neighbours[a].append((b, w))
    return neighbours


GRAPH = build_graph(EDGES, NODES)


def search(start, goal, heuristic):
    open_heap = []
    heapq.heappush(open_heap, (heuristic[start], 0, start, [start]))
    reached = {start: 0}
    order = []
    table = []
    while open_heap:
        f_value, cost, node, route = heapq.heappop(open_heap)
        if cost != reached[node]:
            continue
        order.append(node)
        table.append((node, cost, heuristic[node], f_value))
        if node == goal:
            return cost, route, order, table
        for nxt, step in GRAPH[node]:
            new_cost = cost + step
            if new_cost < reached.get(nxt, float("inf")):
                reached[nxt] = new_cost
                heapq.heappush(open_heap, (new_cost + heuristic[nxt], new_cost, nxt, route + [nxt]))
    return None, [], order, table


estimate = dict(ESTIMATES)
actual = dict(ACTUAL)

print("Task 1 A* g, h, f:", search("S", "G", estimate)[3])
print("Task 2 A*:", search("S", "G", estimate))
print("Task 2 UCS:", search("S", "G", dict.fromkeys(estimate, 0)))
print("Task 2 expansions, A* 3, UCS 4, goal not counted")
print("Audit h <= true:", [(k, estimate[k] <= actual[k]) for k in estimate])
changed = dict(estimate)
changed["C"] = 10
print("Task 3 overestimate h(C) 2 to 10:", search("S", "G", changed))
