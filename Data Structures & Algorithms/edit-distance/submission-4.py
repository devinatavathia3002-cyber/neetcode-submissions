class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        
        # fake dp
        # m, n = len(word1), len(word2)
        # dp = defaultdict(int)

        # def backtrack(i, j):
        #     if dp[(i, j)]:
        #         return dp[(i, j)]

        #     if i == m and j == n:
        #         return 0
        #     elif j == n:
        #         return (m - i)
        #     elif i == m:
        #         return (n - j)
            
        #     dp[(i, j)] = 0
        #     if word1[i] == word2[j]:
        #         dp[(i, j)] = backtrack(i + 1, j + 1)
        #     else:
        #         dp[(i, j)] = min(backtrack(i, j + 1), backtrack(i + 1, j), backtrack(i + 1, j + 1)) + 1
            
        #     return dp[(i, j)]


        # return backtrack(0, 0)

        # reall dp
        m, n = len(word1), len(word2)
        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]

        # base cases
        for i in range(m + 1):
            dp[i][n] = m - i
        for j in range(n + 1):
            dp[m][j] = n - j

        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if word1[i] == word2[j]:
                    dp[i][j] = dp[i + 1][j + 1]
                else:
                    dp[i][j] = min(dp[i][j + 1], dp[i + 1][j], dp[i + 1][j + 1]) + 1

        return dp[0][0]

