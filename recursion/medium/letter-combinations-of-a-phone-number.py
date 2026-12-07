# Letter Combinations of a Phone Number
# https://leetcode.com/problems/letter-combinations-of-a-phone-number/description/
def letterCombinations(digits: str) -> list[str]:
    digitToChar = {
        "2": ["a", "b", "c"],
        "3": ["d", "e", "f"],
        "4": ["g", "h", "i"],
        "5": ["j", "k", "l"],
        "6": ["m", "n", "o"],
        "7": ["p", "q", "r", "s"],
        "8": ["t", "u", "v"],
        "9": ["w", "x", "y", "z"],
    }
    result = []
    def helper(curr, k):
        n = len(digits)
        if k >= n:
            result.append(curr)
            return
        digit = digits[k]
        chars = digitToChar[digit]
        for char in chars:
            helper(curr + char, k + 1)

    helper("", 0)
    return result
print(letterCombinations("23"))