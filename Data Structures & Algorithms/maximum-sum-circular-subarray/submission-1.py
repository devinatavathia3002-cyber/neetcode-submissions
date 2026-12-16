class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        # og: [1,-2,3,-2]
        # edited: [1, -2, 3, -2, 1, -2, 3, -2]

        currMax, globalMax = 0, nums[0]
        currMin, globalMin = 0, nums[0]
        totalSum = 0

        for num in nums:
            totalSum += num
            currMax = max(currMax + num, num)
            currMin = min(currMin + num, num)

            globalMax = max(globalMax, currMax)
            globalMin = min(globalMin, currMin)


        if globalMax < 0:
            return globalMax
        return max(totalSum - globalMin, globalMax)