class Solution:
    def climbStairs(self, n: int) -> int:

        dp = {}
        
        def climb(val):
            if val in dp:
                return dp[val]

            if val == n:
                return 1
            if val > n:
                return 0
            
            dp[val] = climb(val + 1) + climb(val + 2)
            return dp[val]
        
        return climb(0)