class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        s = sorted(arr, key = lambda i: abs(i-x))
        return sorted(s[:k])
        