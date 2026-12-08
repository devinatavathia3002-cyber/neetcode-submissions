class Solution:
    def rob(self, nums: List[int]) -> int:

        # dp = {}
        
        # def maxRob(i):
        #     if i >= len(nums):
        #         return 0
            
        #     if i in dp:
        #         return dp[i]

        #     dp[i] = max(maxRob(i + 2) + nums[i], maxRob(i + 1))
        #     return dp[i]
        
        # return maxRob(0)

        # with true dp, not memo

        dp = [0] * len(nums)
        dp[len(nums) - 1] = nums[len(nums) - 1]
        dp[len(nums) - 2] = max(nums[len(nums) - 2], dp[len(nums) - 1])

        for i in range(len(nums) - 3, -1, -1):
            dp[i] = max(nums[i] + dp[i + 2], dp[i + 1])

        return dp[0]