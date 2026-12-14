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


