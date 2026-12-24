# Surrounded Regions
# https://leetcode.com/problems/surrounded-regions/description/
# Time Complexity: O(m * n), where m is the number of rows and n is the number of columns (each cell is processed at most once during BFS, plus the final grid scan).
# Space Complexity: O(m * n) for the BFS queue in the worst case (modifies the board in-place).

from collections import deque
def solve(board: list[list[str]]) -> None:
    m = len(board)
    n = len(board[0])
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    queue = deque()
    def mark(row, col):
        if board[row][col] == 'O':
            queue.append([row, col])
            board[row][col] = 'M'
    for row in range(m):
        mark(row, 0)
        mark(row, n - 1)
    for col in range(n):
        mark(0, col)
        mark(m - 1, col)
    while queue:
        [row,col] = queue.popleft()
        for dr, dc in directions:
            new_row = row + dr
            new_col = col + dc
            if 0 <= new_row < m and 0 <= new_col < n:
                mark(new_row, new_col)
    for row in range(m):
        for col in range(n):
            if board[row][col] == 'O':
                board[row][col] = 'X'
            if board[row][col] == 'M':
                board[row][col] = 'O'


board = [["X", "X", "X", "X"],
         ["X", "O", "O", "X"],
         ["X", "X", "O", "X"],
         ["X", "O", "X", "X"]]

solve(board)
print(board)



