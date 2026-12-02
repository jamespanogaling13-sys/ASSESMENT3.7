from collections import deque


labels = list("PANOGALING")
adj = {i: [] for i in range(len(labels))}


def add_edge(u, v):
    adj[u].append(v)
    adj[v].append(u)  # Undirected graph edge


def bfs(start):
    visited = [False] * len(labels)
    queue = deque([start])
    visited[start] = True
    result = []

    while queue:
        curr = queue.popleft()
        result.append(labels[curr])

        for neighbor in adj[curr]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)

    print("Graph BFS:", " - ".join(result))


def dfs(curr, visited=None, result=None):
    if visited is None:
        visited = [False] * len(labels)
    if result is None:
        result = []

    visited[curr] = True
    result.append(labels[curr])

    for neighbor in adj[curr]:
        if not visited[neighbor]:
            dfs(neighbor, visited, result)

    return result


if __name__ == "__main__":
    add_edge(0, 1)  # P - A
    add_edge(0, 2)  # P - N
    add_edge(0, 3)  # P - O
    add_edge(1, 4)  # A - G
    add_edge(2, 5)  # N - A
    add_edge(3, 6)  # O - L
    add_edge(4, 7)  # G - I
    add_edge(5, 8)  # A - N
    add_edge(6, 9)  # L - G

    bfs(0)
    dfs_result = dfs(0)
    print("Graph DFS:", " - ".join(dfs_result))