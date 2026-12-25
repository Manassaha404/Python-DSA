# Undirected Graph Cycle
# https://www.geeksforgeeks.org/problems/detect-cycle-in-an-undirected-graph/1
# Time Complexity: O(V + E) — each vertex and edge is traversed at most once (both BFS and DFS)
# Space Complexity: O(V) — for the visited array and recursion stack (DFS) / queue (BFS)
from collections import deque
def isCycle(adj: list) -> bool:
    n = len(adj)
    visited = [False] * n
    # by breath first search
    def bfs(start):
        queue = deque([start])
        visited[start[1]] = True
        while queue:
            [come_from, current_node] = queue.popleft()
            adjacent = adj[current_node]
            if adjacent:
                for neighbor in adjacent:
                    if neighbor != come_from:
                        if visited[neighbor]:
                            return True
                        visited[neighbor] = True
                        queue.append([current_node,neighbor])
        return False

    # by depth first search
    def dfs (start):
        [come_from, current_node] = start
        visited[current_node] = True
        adjacent = adj[current_node]
        if adjacent:
            for neighbor in adjacent:
                if neighbor != come_from:
                    if visited[neighbor]:
                        return True
                    if dfs([current_node,neighbor]):
                        return True
        return False
    for i in  range(n):
        if not visited[i] and dfs([-1, i]):
            return True
    return False
print(isCycle([[3], [2, 3], [3, 1], [2, 0, 1]]))



