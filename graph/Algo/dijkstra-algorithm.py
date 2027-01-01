"""
Dijkstra's Algorithm (Shortest Path in a Weighted Graph)

Theory:
- Finds the shortest distance from a single source node `src` to all other nodes
  in a graph with non-negative edge weights (w >= 0).
- Uses a greedy approach with edge relaxation:
  1. Initialize all distances to infinity, except dist[src] = 0.
  2. Repeatedly pop the node `u` with the smallest known distance from a min-heap (priority queue).
  3. For each neighbor `v` with edge weight `w`, check if `dist + w < dist[v]`.
     If so, update `dist[v]` (relaxation) and push `(dist[v], v)` into the min-heap.
- Does NOT work with negative edge weights because once a node is popped with the
  minimum distance, a later negative edge could still produce a shorter path to it.

Why we don't use a normal queue (FIFO):
- A normal queue processes nodes in the order they were discovered (level by level /
  by number of edges), which only guarantees shortest paths when all edge weights are equal (BFS).
- In a weighted graph, a path with MORE edges can have a SMALLER total weight than a
  path with fewer edges. A normal queue would process nodes via longer/suboptimal paths
  first, causing unnecessary repeated relaxations and re-pushing the same nodes many times.
- A priority queue (min-heap) always explores the node with the smallest current distance
  first, guaranteeing the first time a node is popped (with non-negative weights), its
  distance is already final and optimal.

Time Complexity: O((V + E) log V)  [often simplified to O(E log V) for connected graphs]
How it comes:
- Let V = number of vertices, E = number of edges.
- Heap size can grow up to O(E) in the worst case (since each edge relaxation can push a pair).
- Heap push/pop operations take O(log(heap size)) = O(log E).
- Since E <= V^2 in a simple graph, log E <= log(V^2) = 2 log V = O(log V).
- Total work:
  * Pushing/popping vertices & edges: at most E pushes and pops -> O(E log V)
  * Initializing distances & visiting all vertices -> O(V)
  * Note: Without skipping stale entries (`if dist > dist_from_src[u]: continue`),
    outdated entries are popped and their adjacency lists re-scanned, though worst-case
    stays O((V + E) log V) if stale entries are skipped (a good standard optimization).
  * Overall: O((V + E) log V).

Space Complexity: O(V + E)
- Distance array `dist_from_src`: O(V)
- Priority queue `pq`: O(V) to O(E) in the worst case (duplicate entries for the same node)
- Adjacency list `adj` (input representation): O(V + E)
- Overall auxiliary space: O(V + E) (or O(V) if only counting the distance array + unique vertices).
"""

# by priority queue
import heapq
def dijkstra(adj: list[list[list[int]]], src: int) -> list[float | int]:
    n = len(adj)
    pq = []
    dist_from_src = [float('inf')] * n
    dist_from_src[src] = 0
    heapq.heappush(pq, (0, src))
    while pq:
        dist, u = heapq.heappop(pq)
        if dist_from_src[u] < dist:
            continue
        for v, w in adj[u]:
            next_dist = dist + w
            if next_dist < dist_from_src[v]:
                dist_from_src[v] = next_dist
                heapq.heappush(pq, (next_dist, v))
    return dist_from_src
adj = [[[1, 1], [2, 6]], [[0, 1], [2, 3]], [[0, 6], [1, 3]]]
src = 2
print(dijkstra(adj, src))
