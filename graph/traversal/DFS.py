from typing import Dict, List, Hashable
# Space Complexity -> O(3N)
# Time Complexity -> O(N) + + O(2E) 
def dfs(graph: Dict[Hashable, List[Hashable]], start: Hashable) -> List[Hashable]:
    order = []
    visited = {start}
    def helper(node: Hashable) -> None:
        order.append(node)
        visited.add(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                helper(neighbor)
    helper(start)
    return order
graph = {
    "A": ["B", "C"],
    "B": ["A", "D", "E"],
    "C": ["A", "F"],
    "D": ["B"],
    "E": ["B", "F"],
    "F": ["C", "E"],
}
print(dfs(graph, "A"))