# Combination Sum
# https://leetcode.com/problems/combination-sum/description/

def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
    result = []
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
            if sum + c <= target:
                helper(curr + [c], sum + c, i)
            i += 1
    helper([], 0, 0)
    return result

# Time Complexity: O(2^target * k) - where k is the average length of a combination; in the worst case (e.g. candidate 1), recursion depth is target, giving up to 2^target calls, each taking O(k) to copy
# Space Complexity: O(target / min_candidate) - recursion call stack depth reaches at most target / min(candidates) (excluding output list)

print(combinationSum([8,7,4,3], 11))

def combinationSumII(candidates: list[int], target: int) -> list[list[int]]:
    result = []
    candidates.sort()
    def helper(curr, sum, i):
        nonlocal result
        nonlocal candidates
        nonlocal target
        if sum == target:
            result.append(curr)
            return
        while i < len(candidates):
            if sum + candidates[i] <= target:
                helper(curr + [candidates[i]], sum + candidates[i], i + 1)
            c = candidates[i]
            while i < len(candidates) and candidates[i] == c:
                i += 1
    helper([], 0, 0)
    return result

# Time Complexity: O(n log n + 2^n * k) - sorting takes O(n log n); each element can be included or excluded leading to up to 2^n states, with O(k) time to copy each valid combination of length k <= n
# Space Complexity: O(n) - recursion call stack depth is at most n, and Python's sort uses O(n) auxiliary space (excluding output list)

print(combinationSumII([10,1,2,7,6,1,5], 8))
