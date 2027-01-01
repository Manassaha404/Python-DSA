# Word Ladder II
# https://www.geeksforgeeks.org/problems/word-ladder-ii/1

"""
Time & Space Complexity:
Let:
- N = len(wordList) (number of words)
- L = len(beginWord) (length of each word)
- K = max unique characters at any position in wordList (<= 26 for lowercase English letters)
- D = length of the shortest transformation sequence (D <= N + 1)
- P = total number of partial/complete shortest-path sequences pushed into the queue
      (NOTE: P can be exponential in N in the worst case because multiple shortest
       paths can visit the same word at the same BFS level!)

Time Complexity: O(N * L + P * (L^2 * K + D))
- Building `hashMap` & `wordListSet`: O(N * L)
- For each queued entry `(word, sequence)` (up to P entries):
  * Trying all positions `i` (L) and letters in `hashMap[i]` (K): L * K candidates
  * Creating `newWord` (`word[:i] + letter + word[i+1:]`) + set lookup: O(L) each
    -> O(L^2 * K) per queued entry
  * Copying `sequence + [newWord]` when valid: O(D) per pushed entry
- `wordListSet -= visited` across all levels: O(N) total (each word removed at most once)
- With a fixed alphabet (K <= 26): simplifies to O(N * L + P * (L^2 + D))
- Worst case: Exponential in N (since P itself can be exponential).

Space Complexity: O(N * L + P * D * L)
- `wordListSet`: O(N * L)
- `hashMap`: O(L * K) (<= O(L) for lowercase English letters)
- `visited`: O(N) per level (references)
- `queue` & `result`: store up to P sequences of length up to D, each holding words of length L
  -> O(P * D * L) (or O(P * D) if not counting characters inside string objects)
"""

from collections import deque
def ladderLength(beginWord: str, endWord: str, wordList: list[str]):
    wordLen = len(beginWord)
    hashMap = {i: {word[i] for word in wordList} for i in range(wordLen)}
    wordListSet = set(wordList)
    queue = deque()
    queue.append([beginWord, [beginWord]])
    result = []
    while queue:
        n = len(queue)
        visited = set()
        for _ in range(n):
            word, sequence = queue.popleft()
            if word == endWord:
                result.append(sequence)
                continue
            for i in range(wordLen):
                for letter in hashMap[i]:
                    newWord = word[:i] + letter + word[i + 1:]
                    if newWord in wordListSet:
                        queue.append([newWord, sequence + [newWord]])
                        visited.add(newWord)
        if result:
            break
        wordListSet -= visited
    return result

beginWord = "hit"
endWord = "cog"
wordList = ["hot", "dot", "dog", "lot", "log", "cog"]
print(ladderLength(beginWord, endWord, wordList))