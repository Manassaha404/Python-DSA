# Course Schedule II
# https://leetcode.com/problems/course-schedule-ii/description/


# By Depth First Search
# Time Complexity: O(V + E) standard (with list concatenation below, worst-case graph build is O(V + E^2))
#   - V = numCourses, E = len(prerequisites).
#   - Building the graph: O(V + E) using .append(), or O(V + E^2) in the worst case due to `graph[u] + [v]` copying lists.
#   - DFS visits each vertex and explores each edge once: O(V + E).
#   - Reversing the stack: O(V).
# Space Complexity: O(V + E)
#   - Adjacency list (graph): O(V + E).
#   - visited, pathVisited, stack, and recursion call stack: O(V) each.
def findOrder(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    graph = [[]] * numCourses
    for pair in prerequisites:
        graph[pair[1]] = graph[pair[1]] + [pair[0]]
    visited = [False] * numCourses
    pathVisited = [False] * numCourses
    stack = []
    isCycle = False
    def dfs(start):
        nonlocal isCycle
        visited[start] = True
        pathVisited[start] = True
        adj_nodes = graph[start]
        for node in adj_nodes:
            if pathVisited[node]:
                isCycle = True
                return
            if not visited[node]:
                dfs(node)
        stack.append(start)
        pathVisited[start] = False
    for i in range(numCourses):
        if not visited[i]:
            dfs(i)
    if isCycle:
        return []
    stack.reverse()
    return stack

