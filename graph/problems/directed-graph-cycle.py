# Directed Graph Cycle
# https://www.geeksforgeeks.org/problems/detect-cycle-in-a-directed-graph/1
# Time Complexity: O(V + E) 
# Space Complexity: O(V) for visited, pathVisited, and recursion stack
def isCyclic(adj: list[list[int]]) -> bool:
    n = len(adj)
    visited = [False] * n
    pathVisited = [False] * n
    def dfs (start):
        current_node = start
        visited[current_node] = True
        pathVisited[current_node] = True
        adjacent = adj[current_node]
        if adjacent:
            for neighbor in adjacent:
                if pathVisited[neighbor]:
                    return True
                if not visited[neighbor] and dfs(neighbor):
                    return True
        pathVisited[current_node] = False
        return False
    for i in  range(n):
        if not visited[i] and dfs(i):
            return True
    return False
adj = [[1], [0], [3], [2], [5], [4], [], [], []]
print(isCyclic(adj))