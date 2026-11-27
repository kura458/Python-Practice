
# ==========================================
# GRAPH ALGORITHMS TOOLKIT
# ==========================================


def get_nodes(graph):
    """Return all nodes in the graph."""
    nodes = list(graph.keys())

    for neighbors in graph.values():
        for neighbor in neighbors:
            if neighbor not in nodes:
                nodes.append(neighbor)

    return nodes


# 1. Breadth-First Search (BFS)
def bfs(graph, start):
    if start not in get_nodes(graph):
        return []

    visited = []
    queue = [start]

    while queue:
        node = queue.pop(0)

        if node not in visited:
            visited.append(node)

            for neighbor in graph.get(node, []):
                if neighbor not in visited and neighbor not in queue:
                    queue.append(neighbor)

    return visited


# 2. Depth-First Search (DFS)
def dfs(graph, start):
    if start not in get_nodes(graph):
        return []

    visited = []
    stack = [start]

    while stack:
        node = stack.pop()

        if node not in visited:
            visited.append(node)

            for neighbor in reversed(graph.get(node, [])):
                if neighbor not in visited:
                    stack.append(neighbor)

    return visited


# 3. Adjacency List to Matrix
def adjacency_list_to_matrix(graph):
    nodes = sorted(get_nodes(graph))
    node_index = {node: i for i, node in enumerate(nodes)}

    matrix = [[0 for _ in nodes] for _ in nodes]

    for node, neighbors in graph.items():
        for neighbor in neighbors:
            matrix[node_index[node]][node_index[neighbor]] = 1

    return matrix


# 4. Adjacency Matrix to List
def adjacency_matrix_to_list(matrix):
    graph = {}

    for i, row in enumerate(matrix):
        graph[i] = []

        for j, value in enumerate(row):
            if value != 0:
                graph[i].append(j)

    return graph


# 5. Dijkstra's Shortest Path Algorithm
def dijkstra(graph, start):
    nodes = get_nodes(graph)

    if start not in nodes:
        return {}

    distances = {node: float("inf") for node in nodes}
    distances[start] = 0

    unvisited = nodes.copy()

    while unvisited:
        current = min(
            unvisited,
            key=lambda node: distances[node]
        )

        if distances[current] == float("inf"):
            break

        unvisited.remove(current)

        for neighbor, weight in graph.get(current, {}).items():
            if weight < 0:
                raise ValueError("Dijkstra does not support negative weights.")

            new_distance = distances[current] + weight

            if new_distance < distances[neighbor]:
                distances[neighbor] = new_distance

    return distances


# 6. Cycle Detection in an Undirected Graph
def has_cycle(graph):
    visited = set()

    def visit(node, parent):
        visited.add(node)

        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                if visit(neighbor, node):
                    return True
            elif neighbor != parent:
                return True

        return False

    for node in get_nodes(graph):
        if node not in visited:
            if visit(node, None):
                return True

    return False


# 7. Connected Components
def connected_components(graph):
    visited = set()
    components = []

    for start in get_nodes(graph):
        if start not in visited:
            component = []
            stack = [start]
            visited.add(start)

            while stack:
                node = stack.pop()
                component.append(node)

                for neighbor in graph.get(node, []):
                    if neighbor not in visited:
                        visited.add(neighbor)
                        stack.append(neighbor)

            components.append(component)

    return components


# 8. Topological Sorting (Kahn's Algorithm)
def topological_sort(graph):
    nodes = get_nodes(graph)

    indegree = {node: 0 for node in nodes}

    for neighbors in graph.values():
        for neighbor in neighbors:
            indegree[neighbor] += 1

    queue = [
        node for node in nodes
        if indegree[node] == 0
    ]

    result = []

    while queue:
        node = queue.pop(0)
        result.append(node)

        for neighbor in graph.get(node, []):
            indegree[neighbor] -= 1

            if indegree[neighbor] == 0:
                queue.append(neighbor)

    if len(result) != len(nodes):
        raise ValueError("Graph contains a cycle.")

    return result


# 9. Prim's Minimum Spanning Tree
def prim_mst(graph, start=None):
    nodes = get_nodes(graph)

    if not nodes:
        return [], 0

    if start is None:
        start = nodes[0]

    if start not in nodes:
        raise ValueError("Starting node does not exist.")

    visited = {start}
    edges = []
    total_weight = 0

    while len(visited) < len(nodes):
        best_edge = None

        for node in visited:
            for neighbor, weight in graph.get(node, {}).items():
                if neighbor not in visited:
                    if best_edge is None or weight < best_edge[2]:
                        best_edge = (node, neighbor, weight)

        if best_edge is None:
            break

        source, destination, weight = best_edge

        visited.add(destination)
        edges.append(best_edge)
        total_weight += weight

    return edges, total_weight


# 10. Kruskal's Minimum Spanning Tree
def kruskal_mst(graph):
    nodes = get_nodes(graph)
    edges = []

    for node, neighbors in graph.items():
        for neighbor, weight in neighbors.items():
            if (weight is None):
                continue

            if not any(
                {edge[0], edge[1]} == {node, neighbor}
                for edge in edges
            ):
                edges.append((node, neighbor, weight))

    edges.sort(key=lambda edge: edge[2])

    parent = {node: node for node in nodes}

    def find(node):
        if parent[node] != node:
            parent[node] = find(parent[node])
        return parent[node]

    mst = []
    total_weight = 0

    for source, destination, weight in edges:
        root_source = find(source)
        root_destination = find(destination)

        if root_source != root_destination:
            parent[root_source] = root_destination
            mst.append((source, destination, weight))
            total_weight += weight

    return mst, total_weight
