class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:
        # run the binary search on the left half then the right half

        # find the peak
        left = 0
        right = mountainArr.length()-1
        peak = None

        while left < right:
            mid = left + (right - left) // 2
            if mountainArr.get(mid) < mountainArr.get(mid + 1):
                left = mid + 1
            elif mountainArr.get(mid) > mountainArr.get(mid+1):
                right = mid

        peak = right
        # left half
        left = 0
        right = peak

        while left <= right:
            mid = left + (right - left) // 2

            if mountainArr.get(mid) < target:
                left = mid + 1
            elif mountainArr.get(mid) > target:
                right = mid - 1
            else:
                return mid

        # Check right half
        left = peak
        right = mountainArr.length()-1

        while left <= right:
            mid = left + (right - left) // 2

            if mountainArr.get(mid) < target:
                right = mid - 1
            elif mountainArr.get(mid) > target:
                left = mid + 1
            else:
                return mid
        return -1
        