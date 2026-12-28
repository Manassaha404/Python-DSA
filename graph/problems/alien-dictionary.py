# Alien Dictionary
# https://www.geeksforgeeks.org/problems/alien-dictionary/1

# Time Complexity: O(C + U + E) -> O(C) for non-empty words (O(C + N) if empty strings exist)
#   where C = total characters across all words, U = unique characters (vertices),
#   N = number of words, and E = unique edges (E <= min(N - 1, U^2)).
#   - Building graph & comparing adjacent words: O(C) (O(N) loop iterations)
#   - DFS topological sort: O(U + E)
#   - Building final string with `"".join(order)`: O(U)
#   (For non-empty words, U <= C and E <= N - 1 < C, so O(C + U + E) = O(C).)
# Space Complexity: O(U + E)
#   - Adjacency set `graph`: O(U + E) (edges deduplicated, E <= min(N - 1, U^2))
#   - `visited`, `pathvisited`, recursion stack, and `order`: O(U)
def findOrder(words: list[str]):
    n = len(words)
    graph = {c: set() for word in words for c in word}
    for i in range(n - 1):
        word = words[i]
        next_word = words[i + 1]
        word_len = len(word)
        next_word_len = len(next_word)
        mismatch = False
        for j in range(word_len):
            if j < next_word_len and word[j] != next_word[j]:
                graph[next_word[j]].add(word[j])
                mismatch = True
                break
        if not mismatch and word_len > next_word_len:
            return ""
    def topoSort():
        visited = set()
        pathvisited = set()
        isCycle = False
        order = []
        def dfs(l):
            nonlocal order
            nonlocal isCycle
            visited.add(l)
            pathvisited.add(l)
            adj_letters = graph[l]
            for letter in adj_letters:
                if letter in pathvisited:
                    isCycle = True
                    return
                if letter not in visited:
                    dfs(letter)
            pathvisited.remove(l)
            order.append(l)
        for letter in graph:
            if letter not in visited:
                dfs(letter)
        if isCycle:
            return ""
        else:
            return "".join(order)
    return topoSort()


print(findOrder(["baa", "abcd", "abca", "cab", "cad"]))


