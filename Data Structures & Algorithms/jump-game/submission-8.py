class Solution:
    def canJump(self, nums: List[int]) -> bool:
        # recursive sol
        # dp = {}
        # def backtrack(i):
        #     if i in dp:
        #         return dp[i]

        #     if i >= len(nums) - 1:
        #         return True
        #     if nums[i] == 0:
        #         return False
            
        #     dp[i] = False
        #     for j in range(1, nums[i] + 1):
        #         if backtrack(i + j):
        #             dp[i] = True
            
        #     return dp[i]
        
        # return backtrack(0)

        dp = [False] * len(nums)
        dp[len(nums) - 1] = True

        for i in range(len(nums) - 2, -1, -1):
            curr = nums[i]
            for j in range(1, curr + 1):
                if (i + j) >= len(nums) or dp[i + j]:
                    dp[i] = True
        
        return dp[0]