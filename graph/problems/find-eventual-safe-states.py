# Find Eventual Safe States
# https://leetcode.com/problems/find-eventual-safe-states/description/ 

# Time Complexity: O(V + E + V log V) — DFS takes O(V + E), sorting safe_nodes takes O(V log V)
# Space Complexity: O(V) — visited, pathVisited, recursion stack, and safe_nodes
def eventualSafeNodes(graph: list[list[int]]) -> list[int]:
    n = len(graph)
    visited = [False] * n
    pathVisited = [False] * n
    safe_nodes = []
    def dfs(start):
        current_node = start
        visited[current_node] = True
        pathVisited[current_node] = True
        adjacent = graph[current_node]
        if adjacent:
            for neighbor in adjacent:
                if pathVisited[neighbor]:
                    return True
                if not visited[neighbor] and dfs(neighbor):
                    return True
        pathVisited[current_node] = False
        safe_nodes.append(start)
        return False

    for i in range(n):
        if not visited[i]:
            dfs(i)
    safe_nodes = sorted(safe_nodes)
    return safe_nodes
graph = [[1, 2], [2, 3], [5], [0], [5], [], []]
print(eventualSafeNodes(graph))


from collections import deque
# Time Complexity: O(V + E + V log V) — building reversed graph & BFS take O(V + E), sorting takes O(V log V)
# Space Complexity: O(V + E) — reversed adjacency list takes O(V + E); inDeg, queue, and stack take O(V)
def eventualSafeNodes(graph: list[list[int]]) -> list[int]:
    n = len(graph)
    adj = [[] for _ in range(n)]
    inDeg = [0] * n
    queue = deque()
    stack = []
    for i in range(n):
        for neighbor in graph[i]:
            adj[neighbor].append(i)
            inDeg[i] += 1
    for i in range(n):
        if inDeg[i] == 0:
            queue.append(i)
    while queue:
        node = queue.popleft()
        stack.append(node)
        for node in adj[node]:
            inDeg[node] -= 1
            if inDeg[node] == 0:
                queue.append(node)
    return sorted(stack)

graph = [[1, 2], [2, 3], [5], [0], [5], [], []]
print(eventualSafeNodes(graph))
