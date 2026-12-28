# Loud and Rich
# https://leetcode.com/problems/loud-and-rich/description/
# brute force
# Time Complexity: O(V * (V + E)) (worst-case O(V^3) on a dense DAG)
#   where V = len(quiet) (people/nodes) and E = len(richer) (edges).
#   - Building graph: O(V + E)
#   - DFS with `richOrder[curr] |= richOrder[node]` per edge: O(V * E) worst case
#   - Scanning each person's `richOrder` set to find the quietest: O(V^2) worst case
# Space Complexity: O(V^2 + E) (O(V^2) on a simple DAG since E <= V*(V-1)/2)
#   - `graph`: O(V + E)
#   - `richOrder` (dict of sets, each up to V nodes): O(V^2) worst case
#   - `visited`, `answer`, recursion stack: O(V)
def loudAndRich(self, richer: list[list[int]], quiet: list[int]) -> list[int]:
    n = len(quiet)
    graph = [[] for _ in range(n)]
    for rich, poor in richer:
        graph[poor].append(rich)
    richOrder = {p: set() for p in range(n)}
    visited = [False] * n
    def dfs(curr):
        visited[curr] = True
        adj_nodes = graph[curr]
        richOrder[curr].add(curr)
        for node in adj_nodes:
            if not visited[node]:
                dfs(node)
            richOrder[curr] |= richOrder[node]
    for i in range(n):
        if not visited[i]:
            dfs(i)
    answer = [-1] * n
    for i in range(n):
        richer_persons = richOrder[i]
        least_quite_level = float("inf")
        least_quite_person = i
        for person in richer_persons:
            if quiet[person] < least_quite_level:
                least_quite_level = quiet[person]
                least_quite_person = person
        answer[i] = least_quite_person
    return answer





# most optimal approach
# Time Complexity: O(V + E)
#   where V = len(quiet) (people/nodes) and E = len(richer) (edges).
#   - Building graph: O(V + E)
#   - DFS visits each node and traverses each edge once, doing O(1) work per edge
# Space Complexity: O(V + E)
#   - `graph`: O(V + E)
#   - `visited`, `answer`, recursion stack: O(V)
def loudAndRich(richer: list[list[int]], quiet: list[int]) -> list[int]:
    n = len(quiet)
    graph = [[] for _ in range(n)]
    for rich, poor in richer:
        graph[poor].append(rich)
    visited = [False] * n
    answer = list(range(n))
    def dfs(curr):
        visited[curr] = True
        adj_nodes = graph[curr]
        least_quite_person = curr
        for node in adj_nodes:
            if not visited[node]:
                dfs(node)
            if quiet[answer[node]] < quiet[least_quite_person]:
                least_quite_person = answer[node]
        answer[curr] = least_quite_person
    for i in range(n):
        if not visited[i]:
            dfs(i)
    return answer
richer = [[1, 0], [2, 1], [3, 1], [3, 7], [4, 3], [5, 3], [6, 3]]
quiet = [3, 2, 5, 4, 6, 1, 7, 0]
print(loudAndRich(richer, quiet))