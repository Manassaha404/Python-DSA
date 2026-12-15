# Number of Islands 
# https://leetcode.com/problems/number-of-islands/description/ 
# Time Complexity: O(m * n), where m is the number of rows and n is the number of columns (each cell is visited at most once).
# Space Complexity: O(m * n) for the visited_grid matrix (and up to O(min(m, n)) for the BFS queue).
from collections import deque
def numIslands(grid: list[list[str]]) -> int:
    m = len(grid)
    n = len(grid[0])
    visited_grid = [[False] * n for _ in range(m)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    def bfs(start):
        queue = deque([start])
        visited_grid[start[0]][start[1]] = True
        while queue:
            node = queue.popleft()
            node_row = node[0]
            node_col = node[1]
            for dr, dc in directions:
                new_row = node_row + dr
                new_col = node_col + dc
                if 0 <= new_row < m and 0 <= new_col < n and grid[new_row][new_col] == "1" and not visited_grid[new_row][
                    new_col]:
                    visited_grid[new_row][new_col] = True
                    queue.append([new_row, new_col])
    count = 0
    for row in range(m):
        for col in range(n):
            if grid[row][col] == "1" and not visited_grid[row][col]:
                count += 1
                bfs([row, col])
    return count

print(numIslands([["1","1","1"],
                  ["0","1","0"],
                  ["1","1","1"]]))