# Combination Sum III
# https://leetcode.com/problems/combination-sum-iii/
def combinationSum3(k: int, n: int) -> list[list[int]]:
    result = []
    def helper(curr, sum, i):
        nonlocal n
        nonlocal k
        nonlocal result
        stop = min(n, 9)
        if len(curr) > k:
            return
        if sum == n and len(curr) == k:
            result.append(curr)
            return
        while i <= stop:
            if sum + i <= n:
                helper(curr + [i], sum + i, i + 1)
            i += 1
    helper([], 0, 1)
    return result

# Time Complexity: O(C(9, k) * k) - we choose k numbers out of digits 1-9; there are at most C(9, k) <= 126 combinations, and copying each valid combination takes O(k) time (bounded, so O(1))
# Space Complexity: O(k) - maximum depth of the recursion call stack is k <= 9 (excluding output list, so O(1))

