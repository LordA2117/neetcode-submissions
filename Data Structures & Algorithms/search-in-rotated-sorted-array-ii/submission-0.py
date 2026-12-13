class Solution:
    def search(self, nums: List[int], target: int) -> bool:
        maxIdx = 0
        for i in range(len(nums)):
            if nums[i] > nums[maxIdx]:
                maxIdx = i
        rotCount = maxIdx + 1
        rotCount = maxIdx + 1
        arr = nums[rotCount:] + nums[:rotCount]
        left = 0
        right = len(arr) - 1
        while left <= right:
            mid = left + (right - left) // 2
            if arr[mid] == target:
                return True
            elif arr[mid] < target:
                left = mid + 1
            elif arr[mid] > target:
                right = mid - 1
        return False
