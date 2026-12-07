def partition(s: str) -> list[list[str]]:
    def isPalindrome(s: str):
        i = 0
        j = len(s) - 1
        while i <= j:
            if s[i] != s[j]:
                return False
            i += 1
            j -= 1
        return True
    result = []
    def helper(curr, sub):
        nonlocal result
        nonlocal s
        if sub == "":
            result.append(curr)
            return
        newSub = ""
        for ch in sub:
            newSub += ch
            if isPalindrome(newSub):
                helper(curr + [newSub], sub[len(newSub):])
    helper([], s)
    return result

print(partition("aab"))