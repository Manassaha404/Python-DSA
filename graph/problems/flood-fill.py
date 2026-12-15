# Flood Fill
# https://leetcode.com/problems/flood-fill/description/
# Time Complexity: O(m * n), where m is the number of rows and n is the number of columns (each cell is visited at most once).
# Space Complexity: O(m * n) for the visited matrix and BFS queue in the worst case.
from collections import deque
def floodFill(image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
    initColor = image[sr][sc]
    m = len(image)
    n = len(image[0])
    visited = [[False] * n for _ in range(m)]
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
    queue = deque([[sr, sc]])
    visited[sr][sc] = True
    while queue:
        node = queue.popleft()
        row = node[0]
        col = node[1]
        image[row][col] = color
        for dr, dc in directions:
            newRow = row + dr
            newCol = col + dc
            if 0 <= newRow < m and 0 <= newCol < n and image[newRow][newCol] == initColor and not visited[newRow][
                newCol]:
                queue.append([newRow, newCol])
                visited[newRow][newCol] = True
    return image