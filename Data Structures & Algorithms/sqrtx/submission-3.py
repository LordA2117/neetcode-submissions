class Solution:
    def mySqrt(self, x: int) -> int:
        left = 0
        right = x
        mid = left + (right-left)//2
        while left <= right:
            mid = left + (right-left)//2
            sq = mid*mid
            if sq < x:
                left = mid+1
            elif sq > x:
                right = mid - 1
            else:
                return mid
        return right
        