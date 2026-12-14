class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        m, n = len(word1), len(word2)
        dp = defaultdict(int)

        def backtrack(i, j):
            if dp[(i, j)]:
                return dp[(i, j)]

            if i == m and j == n:
                return 0
            elif j == n:
                return (m - i)
            elif i == m:
                return (n - j)
            
            dp[(i, j)] = 0
            if word1[i] == word2[j]:
                dp[(i, j)] = backtrack(i + 1, j + 1)
            else:
                dp[(i, j)] = min(backtrack(i, j + 1), backtrack(i + 1, j), backtrack(i + 1, j + 1)) + 1
            
            return dp[(i, j)]


        return backtrack(0, 0)
