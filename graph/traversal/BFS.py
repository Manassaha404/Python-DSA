from collections import deque
from typing import Dict, List, Hashable
# Space Complexity -> O(3N)
# Time Complexity -> O(N) + + O(2E) 
def bfs(graph: Dict[Hashable, List[Hashable]], start: Hashable) -> List[Hashable]:
    visited = {start}
    queue = deque([start])
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                queue.append(neighbor)
                visited.add(neighbor)
    return order
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}
print(bfs(graph, "A"))



# For adjancy matrix 
def bfs(matrix: list[list[int]], start: int) -> list[int]:
    n = len(matrix)
    visited = [False] * n
    queue = deque([start])
    order = []
    visited[start] = True
    while queue:
        node = queue.popleft() 
        order.append(node)
        for neighbor in range(n):
            if matrix[node][neighbor] == 1 and not visited[neighbor]:
                queue.append(neighbor)
                visited[neighbor] = True
    return order

matrix = [
    [0, 1, 1, 0, 0],
    [1, 0, 0, 1, 0],
    [1, 0, 0, 1, 1],
    [0, 1, 1, 0, 0],
    [0, 0, 1, 0, 0],
] 
print(bfs(matrix, 0))


