class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = defaultdict(int)
        prefix[0] = 1
        currSum = 0
        res = 0

        for num in nums:
            currSum += num
            diff = currSum - k
            res += prefix[diff]
            prefix[currSum] += 1
        
        return res

        