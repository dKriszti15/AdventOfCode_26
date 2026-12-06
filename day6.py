from collections import deque

graph = {}

with open("input1.txt") as f:
    for raw_line in f:
        line = raw_line.strip()
        if not line:
            continue

        node, neighbors_raw = line.split("-", 1)
        neighbors = [n.strip() for n in neighbors_raw.split(",") if n.strip()]

        graph.setdefault(node, set())
        for neighbor in neighbors:
            graph[node].add(neighbor)
            graph.setdefault(neighbor, set()).add(node)


def eccentricity(start_node):
    distances = {start_node: 0}
    queue = deque([start_node])

    while queue:
        current = queue.popleft()
        for nxt in graph[current]:
            if nxt not in distances:
                distances[nxt] = distances[current] + 1
                queue.append(nxt)

    if len(distances) != len(graph):
        return float("inf")

    return max(distances.values())


center_node = None
best_eccentricity = float("inf")

for node in graph:
    node_eccentricity = eccentricity(node)
    if node_eccentricity < best_eccentricity:
        center_node = node
        best_eccentricity = node_eccentricity

if center_node is None or best_eccentricity == float("inf"):
    print("No center node: graph is disconnected")
else:
    print(center_node)