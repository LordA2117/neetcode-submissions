class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        left = max(weights)
        right = sum(weights)

        while left <= right:
            mid = left + (right-left)//2

            d = 1
            weight = 0

            for i in range(len(weights)):
                if weight + weights[i] > mid:
                    d += 1
                    weight = 0
                weight += weights[i]
            
            if d > days:
                left = mid+1
            else:
                right = mid-1

        return left

