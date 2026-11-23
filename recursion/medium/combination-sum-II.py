# Combination Sum II
# https://leetcode.com/problems/combination-sum-ii/description/

def combinationSum2(self, candidates: list[int], target: int) -> list[list[int]]:
    result = []
    candidates.sort()
    def helper(curr, sum, i):
        nonlocal result
        nonlocal candidates
        nonlocal target
        n = len(candidates)
        if sum == target:
            result.append(curr)
            return
        while i < n:
            c = candidates[i]
            if c > target:
                break
            if sum + c <= target:
                helper(curr + [c], sum + c, i + 1)
            while i < n and candidates[i] == c:
                i += 1
    helper([], 0, 0)
    return result

# Time Complexity: O(n log n + 2^n * k) - sorting takes O(n log n); in the worst case each element can either be chosen or skipped, leading to at most 2^n recursive states, and copying each valid combination takes O(k) time where k <= n
# Space Complexity: O(n) - recursion call stack depth is at most n, and sorting takes O(n) auxiliary space (excluding output list)
