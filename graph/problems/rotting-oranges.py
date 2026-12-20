# Rotting Oranges
# https://leetcode.com/problems/rotting-oranges/description/
# Time Complexity: O(m * n), where m is the number of rows and n is the number of columns (each cell is processed at most once during BFS, plus two grid scans).
# Space Complexity: O(m * n) for the BFS queue in the worst case (modifies the grid in-place).

def orangesRotting(grid: list[list[int]]) -> int:
    m, n = len(grid), len(grid[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    queue = deque()
    for row in range(m):
        for col in range(n):
            if grid[row][col] == 2:
                queue.append([row, col, 0])
    maxmin = 0
    while queue:
        node = queue.popleft()
        node_row = node[0]
        node_col = node[1]
        node_min = node[2]
        maxmin = max(maxmin, node_min)
        for dr, dc in directions:
            new_row = node_row + dr
            new_col = node_col + dc
            if 0 <= new_row < m and 0 <= new_col < n and grid[new_row][new_col] == 1:
                queue.append([new_row, new_col, node_min + 1])
                grid[new_row][new_col] = 2
    for row in range(m):
        for col in range(n):
            if grid[row][col] == 1:
                return -1
    return maxmin