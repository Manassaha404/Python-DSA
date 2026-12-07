# Subsets II
# https://leetcode.com/problems/subsets-ii/description/

def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
    result = []
    nums.sort()
    def helper(curr, i):
        nonlocal nums
        nonlocal result
        n = len(nums)
        result.append(curr)
        prev = None
        while i < n:
            if prev and prev == nums[i]:
                i += 1
                continue
            else:
                el = nums[i]
                helper(curr + [el], i + 1)
                prev = el
                i += 1
    helper([], 0)
    return result