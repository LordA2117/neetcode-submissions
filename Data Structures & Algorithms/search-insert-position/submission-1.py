class Solution:
    def searchInsert(self, nums: List[int], target: int) -> int:
        import bisect
        # Bisect left returns the index where item can be inserted before its previous occurrences to maintain the order, bisect right returns the same but maintain order after its existing entries. For non-existent elements, they're equal, like in this case. But for ones that exist, use each as per its use case.
        idx = bisect.bisect_left(nums, target)
        return idx
        