# What is Topological Sort?
# Topological sort is a linear ordering of the vertices in a directed graph such that
# for every directed edge u -> v, vertex u comes before vertex v in the ordering.
#
# Example:
# If task A must be done before task B (A -> B), and task B before task C (B -> C),
# then the topological order is: A, B, C.
#
# Note: A graph can have more than one valid topological ordering.
#
# Common real-world uses:
# - Task / job scheduling
# - Course prerequisites
# - Build systems / resolving package dependencies



# Why does Topological Sort only work on a DAG (Directed Acyclic Graph)?
# 1. Why Directed?
#    Topological sort relies on edge direction to show dependency (u must come before v).
#    In an undirected graph, an edge u -- v has no direction, so there is no "before" or "after".
#
# 2. Why Acyclic (no cycles)?
#    If a graph has a cycle (e.g., A -> B -> C -> A), it creates a circular dependency:
#    A must come before B, B before C, and C before A.
#    It is impossible to place all of them in a linear order where every dependency is satisfied.
#
# Therefore, topological sorting is only possible when the graph is both Directed and Acyclic (DAG).

# https://www.geeksforgeeks.org/problems/topological-sort/1

# By Depth First Search
# Time Complexity: O(V + E)
#   - Every vertex is visited once and every edge is explored once.
#   - Reversing the stack takes O(V).
# Space Complexity: O(V)
#   - visited array: O(V), stack: O(V), recursion call stack: O(V) in the worst case.
def topoSort(adj: list[list[int]]) -> list[int]:
    n = len(adj)
    visited = [False] * n
    stack = []
    def dfs(i: int):
        visited[i] = True
        adj_nodes = adj[i]
        for node in adj_nodes:
            if not visited[node]:
                dfs(node)
        stack.append(i)
    for i in range(n):
        if not visited[i]:
            dfs(i)
    stack.reverse()
    return stack

print(topoSort([[], [3], [3], [], [1, 0], [0, 2]]))


# By Breth First Search (Khan's Algo)
# Time Complexity: O(V + E)
#   - Calculating in-degrees takes O(V + E).
#   - Finding initial 0 in-degree vertices takes O(V).
#   - Processing vertices from the queue and traversing all edges takes O(V + E).
# Space Complexity: O(V)
#   - inDeg array: O(V), queue: O(V) in the worst case, result list (stack): O(V).
from collections import deque
def topoSort(adj: list[list[int]]) -> list[int]:
    n = len(adj)
    inDeg = [0] * n
    queue = deque()
    stack = []
    for node in adj:
        for i in node:
            inDeg[i] = inDeg[i] + 1
    for i in range(n):
        if inDeg[i] == 0:
            queue.append(i)
    while queue:
        node = queue.popleft()
        stack.append(node)
        adj_nodes = adj[node]
        for node in adj_nodes:
            inDeg[node] -= 1
            if inDeg[node] == 0:
                queue.append(node)
    return stack
print(topoSort([[], [3], [3], [], [1, 0], [0, 2]]))
