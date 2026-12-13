class Solution:
    def splitArray(self, nums: List[int], k: int) -> int:
        left = max(nums)
        right = sum(nums)

        while left <= right:
            mid = left + (right-left)//2
            numSubs = 1
            totalSum = 0
            for i in range(len(nums)):
                if totalSum + nums[i] > mid:
                    totalSum = 0
                    numSubs += 1
                totalSum += nums[i]
            
            if numSubs > k:
                left = mid+1
            else:
                right = mid - 1
        return left