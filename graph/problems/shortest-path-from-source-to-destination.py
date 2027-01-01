# Shortest Path from Source to Destination
# https://www.geeksforgeeks.org/problems/shortest-path-in-weighted-undirected-graph/1
# this giving time limit Exceeded
import heapq
# 1st approach: storing full path in heap & best_paths
# Time Complexity:  O(E * V log V) worst case
#   - `next_path = path + [v]` runs on every edge check -> O(V) per edge -> O(E * V)
#   - Lexicographical comparison `best_paths[v] > next_path` -> O(V) per tie
#   - Heap push/pop compares `(dist, node, path)` -> O(log V) (plus O(V) on ties)
#   - Equal-distance ties also re-push `v` with the same distance, so `v` can be
#     popped/expanded again (main reason this causes TLE).
# Space Complexity: O(V * E + V^2) (plus O(V + E) for adj)
#   - `best_paths`: up to V paths of length up to V -> O(V^2)
#   - `pq`: up to E entries, each storing a path of length up to V -> O(V * E)
#   - `dist_from_src`: O(V)
def shortestPath(adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
    pq = []
    n = len(adj)
    dist_from_src = [float("inf") for _ in range(n + 1)]
    best_paths = [[] for _ in range(n + 1)]
    dist_from_src[src] = 0
    heapq.heappush(pq, (0, src, [src]))
    while pq:
        dist, node, path = heapq.heappop(pq)
        if dist > dist_from_src[node]:
            continue
        if node == dest:
           return path
        for v, w in adj[node - 1]:
            next_dist = dist + w
            next_path = path + [v]
            if dist_from_src[v] > next_dist or (dist_from_src[v] == next_dist and best_paths[v] > next_path):
                dist_from_src[v] = next_dist
                best_paths[v] = next_path
                heapq.heappush(pq, (next_dist, v, next_path))
    return [-1]


# 2nd approach: parent pointer array `coming_from` + `build()` on ties
# Time Complexity:  O((V + E) log V + E * V) worst case (with tie-breaking)
#   - Standard Dijkstra heap ops: O((V + E) log V)
#   - On equal-distance ties (`elif dist_from_src[v] == next_dist`), calling
#     `build(node)` and `build(coming_from[v])` takes O(V) per tie -> O(E * V) worst case
#   - Note: Without the lexicographical tie-break, time is strictly O((V + E) log V).
# Space Complexity: O(V + E)
#   - `dist_from_src` & `coming_from`: O(V)
#   - `pq`: up to O(E) pairs `(dist, node)` (no paths stored in heap)
#   - `build()` temporary list: O(V)
def shortestPath(adj: list[list[list[int]]], src: int, dest: int) -> list[int]:
    pq = []
    n = len(adj)
    dist_from_src = [float("inf") for _ in range(n + 1)]
    coming_from = [n for n in range(n + 1)]
    coming_from[src] = 0
    dist_from_src[src] = 0
    heapq.heappush(pq, (0, src))
    def build(node: int) -> list[int]:
        path = []
        while node:
            path.append(node)
            node = coming_from[node]
        return path[::-1]
    while pq:
        dist, node = heapq.heappop(pq)
        if dist > dist_from_src[node]:
            continue
        if node == dest:
            return build(node)
        for v, w in adj[node - 1]:
            next_dist = dist + w
            if dist_from_src[v] > next_dist:
                dist_from_src[v] = next_dist
                coming_from[v] = node
                heapq.heappush(pq, (next_dist, v))
            elif dist_from_src[v] == next_dist:
                if build(node) + [v] < build(coming_from[v]) + [v]:
                    coming_from[v] = node
    return [-1]

src = 1
dest = 5
adj = [[[5, 4], [2, 1]],
       [[1, 1], [3, 1]],
       [[2, 1], [5, 2]],
       [],
       [[1, 4], [3, 2]]]
print(shortestPath(adj, src, dest))



