# Shortest Path in Directed Acyclic Graph
# https://www.geeksforgeeks.org/problems/shortest-path-in-directed-acyclic-graph/1

# Time Complexity: O(V + E)
#   where V = number of vertices and E = number of edges.
#   - Building adjacency list `graph`: O(V + E)
#   - DFS topological sort: O(V + E)
#   - Relaxing edges in topological order: O(V + E)
#   - Replacing unreachable `inf` distances with `-1`: O(V)
# Space Complexity: O(V + E)
#   - Adjacency list `graph`: O(V + E)
#   - `visited`, `stack`, `dist`, and DFS recursion stack: O(V)
def shortestPath(src:int,V: int, edges: list[list[int]]):
    graph = [[] for _ in range(V)]
    for u, v, wt in edges:
        graph[u].append([v, wt])
    stack = []
    visited = [False] * V
    def dfs(u):
        visited[u] = True
        for v, wt in graph[u]:
            if not visited[v]:
                dfs(v)
        stack.append(u)
    for u in range(V):
        if not visited[u]:
            dfs(u)
    dist = [float("inf") for _ in range(V)]
    dist[src] = 0
    while stack:
        u = stack.pop()
        distance_from_src = dist[u]
        for v, wt in graph[u]:
            distance = distance_from_src + wt
            if dist[v] > distance:
                dist[v] = distance
    for i in range(V):
        if dist[i] == float("inf"):
            dist[i] = -1
    return dist;
V = 4
edges = [[0, 1, 2], [0, 2, 1]]
print(shortestPath(0, V, edges))