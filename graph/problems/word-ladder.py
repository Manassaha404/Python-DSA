# Word Ladder
from collections import deque
# Time Complexity: O(N * L^2 * K) (simplifies to O(N * L^2) for a fixed alphabet size)
#   where N = number of words in wordList, L = length of each word,
#   and K = max unique characters at any position (K <= min(N, alphabet size)).
#   - Building `hashMap` and `wordListSet`: O(N * L)
#   - BFS expansion: each word is visited at most once (at most N + 1 pops); each
#     tries L positions and up to K letters, constructing/hashing a string of length L -> O(N * L^2 * K)
# Space Complexity: O(N * L)
#   - `hashMap`: O(L * K) (<= O(N * L))
#   - `wordListSet`: O(N * L)
#   - `queue`: up to O(N) `[word, sts]` entries (reusing word references)
def ladderLength(beginWord: str, endWord: str, wordList: list[str]):
    wordLen = len(beginWord)
    hashMap = {i: {word[i] for word in wordList} for i in range(wordLen)}
    print(hashMap)
    wordListSet = set(wordList)
    queue = deque()
    queue.append([beginWord, 1])
    while queue:
        word, sts = queue.popleft()
        if word == endWord:
            return sts
        for i in range(wordLen):
            for letter in hashMap[i]:
                newWord = word[:i] + letter + word[i + 1:]
                if newWord in wordListSet:
                    queue.append([newWord, sts + 1])
                    wordListSet.remove(newWord)
                    added = True
    return 0

beginWord = "hit"
endWord = "cog"
wordList = ["hot","cog","dot","dog","hit","lot","log"]
print(ladderLength(beginWord, endWord, wordList))