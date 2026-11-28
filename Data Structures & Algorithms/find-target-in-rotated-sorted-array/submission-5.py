class Solution:
    def search(self, nums: list[int], target: int) -> int:
        def binarySearch(l, r):
            while l <= r:
                mid = ((r - l) // 2) + l
                if target == nums[mid]:
                    return mid
                elif target > nums[mid]:
                    l = mid + 1
                else:
                    r = mid - 1
            
            return -1

        # find peak, then search    
        if nums[0] <= nums[len(nums) - 1]:
            return binarySearch(0, len(nums) - 1)
    
        peak = -1
        l, r = 0, len(nums) - 1

        while l < r:
            mid = ((r - l) // 2) + l
            if nums[mid] > nums[r]:
                l = mid + 1
            else:
                r = mid
        peak = r - 1

        if target >= nums[0] and target <= nums[peak]:
            return binarySearch(0, peak)
        else:
            return binarySearch(peak + 1, len(nums) - 1)