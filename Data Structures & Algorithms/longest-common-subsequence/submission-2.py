class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        # brute force approach, start at every letter in text1 and see how far you can get in text2
        # optimized??

        m, n = len(text1), len(text2)
        # dp = defaultdict(int)

        # def backtrack(i, j):
        #     if (i, j) in dp:
        #         return dp[(i, j)]
        #     if i == m or j == n:
        #         return 0
            
        #     dp[(i, j)] = 0
        #     if text1[i] == text2[j]:
        #         dp[(i, j)] =  1 + backtrack(i + 1, j + 1)
        #     else:
        #         dp[(i, j)] = max(backtrack(i + 1, j), backtrack(i, j + 1))
            
        #     return dp[(i, j)]
        
        # return backtrack(0, 0)

        dp = [[0 for _ in range(n + 1)] for _ in range(m + 1)]
        for i in range(m - 1, -1, -1):
            for j in range(n - 1, -1, -1):
                if text1[i] == text2[j]:
                    dp[i][j] = 1 + dp[i + 1][j + 1]
                else:
                    dp[i][j] = max(dp[i + 1][j], dp[i][j + 1])

        return dp[0][0]
            