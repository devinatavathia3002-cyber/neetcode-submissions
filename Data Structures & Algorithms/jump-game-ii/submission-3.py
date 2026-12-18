class Solution:
    def jump(self, nums: List[int]) -> int:
        
        # recursive sol

        # def backtrack(i):
        #     if i >= len(nums) - 1:
        #         return 0
        #     if nums[i] == 0:
        #         return 10000
            
        #     res = 10000
        #     for j in range(1, nums[i] + 1):
        #         res = min(res, backtrack(i + j) + 1)
        #     return res
        

        # return backtrack(0)

        dp = [10000] * len(nums)
        dp[-1] = 0

        for i in range(len(nums) - 2, -1, -1):
            curr = nums[i]
            for j in range(1, curr + 1):
                if (i + j) >= len(nums):
                    dp[i] = 1
                else:
                    dp[i] = min(dp[i], dp[i + j] + 1)
        
        return dp[0]