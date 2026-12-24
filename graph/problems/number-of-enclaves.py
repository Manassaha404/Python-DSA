# Number of Enclaves
# https://leetcode.com/problems/number-of-enclaves/description/ 
# Time Complexity: O(m * n), where m is the number of rows and n is the number of columns (each cell is visited at most once).
# Space Complexity: O(m * n) for the BFS queue in the worst case (modifies the grid in-place).

from collections import deque
def numEnclaves(grid: list[list[int]]) -> int:
    m, n = len(grid), len(grid[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def bfs(start):
        queue = deque([start])
        grid[start[0]][start[1]] = 0
        count = 1
        touch_broder = False
        while queue:
            node = queue.popleft()
            node_row = node[0]
            node_col = node[1]
            if node_row in (0, m - 1) or node_col in (0, n - 1):
                touch_broder = True
            for dr, dc in directions:
                new_row = node_row + dr
                new_col = node_col + dc
                if 0 <= new_row < m and 0 <= new_col < n and grid[new_row][new_col] == 1:
                    grid[new_row][new_col] = 0
                    queue.append([new_row, new_col])
                    count += 1
        if touch_broder:
            return 0
        return count

    count = 0
    for row in range(m):
        for col in range(n):
            if grid[row][col] == 1:
                c = bfs([row, col])
                count += c
    return count

print(numEnclaves([[0,0,0,0],[1,0,1,0],[0,1,1,0],[0,0,0,0]]))