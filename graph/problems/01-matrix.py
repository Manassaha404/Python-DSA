# 01 Matrix
# https://leetcode.com/problems/01-matrix/description/
# Time Complexity: O(m * n), where m is the number of rows and n is the number of columns (each cell is enqueued and processed at most once).
# Space Complexity: O(m * n) for the result matrix and the BFS queue in the worst case.

def updateMatrix(mat: list[list[int]]) -> list[list[int]]:
    m, n = len(mat), len(mat[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    result = [[-1] * n for _ in range(m)]
    queue = deque()
    for row in range(m):
        for col in range(n):
            if mat[row][col] == 0:
                queue.append([row, col])
                result[row][col] = 0
    while queue:
        node = queue.popleft()
        node_row = node[0]
        node_col = node[1]
        for dr, dc in directions:
            new_row = node_row + dr
            new_col = node_col + dc
            if 0 <= new_row < m and 0 <= new_col < n and result[new_row][new_col] == -1:
                queue.append([new_row, new_col])
                result[new_row][new_col] = result[node_row][node_col] + 1
    return result