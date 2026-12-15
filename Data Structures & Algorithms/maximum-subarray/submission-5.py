class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        l, r = 0, 0
        maxSum = float("-inf")
        currSum = 0

        while r < len(nums):
            currSum += nums[r]
            if currSum < nums[r]:
                currSum = nums[r]
                l = r
            else:
                maxSum = max(maxSum, currSum)
            
            r += 1

        return max(maxSum, currSum)