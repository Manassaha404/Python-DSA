# Course Schedule
# https://leetcode.com/problems/course-schedule/description/
#
# Time Complexity: O(V + E) standard (with list concatenation below, worst-case graph build is O(V + E^2))
#   - V = numCourses, E = len(prerequisites).
#   - Building the graph: O(V + E) using .append(), or O(V + E^2) in the worst case due to `graph[u] + [v]` copying lists.
#   - DFS visits each vertex and explores each edge once: O(V + E).
# Space Complexity: O(V + E)
#   - Adjacency list (graph): O(V + E).
#   - visited, pathVisited, and recursion call stack: O(V) each.
def canFinish(numCourses: int, prerequisites: list[list[int]]):
    graph = [[]] * numCourses
    for pair in prerequisites:
        graph[pair[1]] = graph[pair[1]] + [pair[0]]
    visited = [False] * numCourses
    pathVisited = [False] * numCourses
    def dfs(start):
        visited[start] = True
        pathVisited[start] = True
        neighbors = graph[start]
        for neighbor in neighbors:
            if pathVisited[neighbor]:
                return True
            if not visited[neighbor] and dfs(neighbor):
                return True
        pathVisited[start] = False
        return False
    for i in range(numCourses):
        if not visited[i] and dfs(i):
            return False
    return True


print(canFinish(2, [[1,0]]))