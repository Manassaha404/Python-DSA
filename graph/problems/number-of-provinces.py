# Number of Provinces 
# https://leetcode.com/problems/number-of-provinces/description/ 
# Time Complexity: O(n^2), where n is the number of cities (each node is visited once and scans all n entries in its adjacency matrix row).
# Space Complexity: O(n) for the visited array and BFS queue.

from collections import deque 
def findCircleNum(isConnected: list[list[int]]) -> int:
    n = len(isConnected) 
    visited = [False] * n
    def bfs(start):
        queue = deque([start]) 
        visited[start] = True 
        while queue:
            node = queue.popleft()
            for neighbor in range(n):
                if isConnected[node][neighbor] == 1 and not visited[neighbor]:
                    queue.append(neighbor) 
                    visited[neighbor] = True 
    count = 0 
    for i in range(n):
        if not visited[i]:
            count += 1 
            bfs(i)
    return count

