class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        start = 0
        min_len = float('inf')
        subarr_sum = 0
        valid_sum_found = False
        for end in range(0, len(nums)):
            subarr_sum += nums[end]

            if subarr_sum >= target:
                valid_sum_found = True
                if (end-start)+1 < min_len:
                    min_len = end-start+1

            while subarr_sum >= target and start <= end:
                subarr_sum -= nums[start]
                start += 1
                if subarr_sum >= target:
                    valid_sum_found = True
                    if (end - start)+1 < min_len:
                        min_len = (end - start)+1
        if not valid_sum_found:
            return 0
        return min_len