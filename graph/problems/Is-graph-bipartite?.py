#  Is Graph Bipartite?
#   https://leetcode.com/problems/is-graph-bipartite/description/
# Time Complexity: O(V + E), where V is the number of vertices and E is the number of edges (each vertex and edge is visited at most once).
# Space Complexity: O(V) for the marked array and the BFS queue in the worst case.

from collections import deque
def isBipartite(graph: list[list[int]]) -> bool:
    n = len(graph)
    marked = [-1] * n
    def check(start):
        marked[start] = 0
        queue = deque([start])
        while queue:
            curr = queue.popleft()
            curr_color = marked[curr]
            adj_nodes = graph[curr]
            adj_node_color = 1 if curr_color == 0 else 0
            for node in adj_nodes:
                if marked[node] == -1:
                    marked[node] = adj_node_color
                    queue.append(node)
                elif marked[node] == curr_color:
                    return False
        return True
    for i in range(n):
        if marked[i] == -1 and not check(i):
            return False
    return True
print(isBipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]))