# N-Queens
# https://leetcode.com/problems/n-queens/description/
def solveNQueens(n: int) -> list[list[str]]:
    positions = []
    def isUnderAttack(prevQueens, newQueenCol):
        newRow = len(prevQueens)
        for row, col in enumerate(prevQueens):
            if col == newQueenCol or abs(col - newQueenCol) == newRow - row:
                return True
        return False
    def helper(curr, i):
        nonlocal n
        if len(curr) == n:
            positions.append(curr)
            return
        while i < n:
            if not isUnderAttack(curr, i):
                helper(curr + [i], 0)
            i += 1
    helper([], 0)
    result = []
    for position in positions:
        p = []
        for queen in position:
            s = ["."] * n
            s[queen] = "Q"
            s = "".join(s)
            p.append(s)
        result.append(p)
    return result

print(solveNQueens(5))