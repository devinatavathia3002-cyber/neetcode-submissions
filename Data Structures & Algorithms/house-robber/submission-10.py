class Solution:
    def rob(self, nums: List[int]) -> int:

        dp = {}
        
        def maxRob(i):
            if i >= len(nums):
                return 0
            
            if i in dp:
                return dp[i]

            dp[i] = max(maxRob(i + 2) + nums[i], maxRob(i + 1))
            return dp[i]
        
        return maxRob(0)