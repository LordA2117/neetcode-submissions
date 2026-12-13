class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        import bisect
        idx = bisect.bisect_left(nums, target)
        return idx
        