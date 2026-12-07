# Word Search
# https://leetcode.com/problems/word-search/description/
def exist(board: list[list[str]], word: str) -> bool:
    rowlen = len(board)
    collen = len(board[0])
    count = Counter(ch for row in board for ch in row)
    need = Counter(word)
    for ch in need:
        if count[ch] < need[ch]:
            return False
    if count[word[0]] > count[word[-1]]:
        word = word[::-1]
    def helper(row, col, k):
        if k == len(word):
            return True
        if row < 0 or col < 0 or row >= rowlen or col >= collen or board[row][col] != word[k]:
            return False
        temp = board[row][col]
        board[row][col] = "."
        k += 1
        find = helper(row + 1, col, k) or helper(row - 1, col, k) or helper(row, col + 1, k) or helper(row, col - 1, k) or helper(row, col + 1, k)
        board[row][col] = temp
        return find
    target = word[0]
    for i in range(rowlen):
        for j in range(collen):
            if board[i][j] == target:
                find = helper(i,j,0)
                if find:
                    return True
    return False
print(exist([["C","A","A"],["A","A","A"],["B","C","D"]], "AAB"))