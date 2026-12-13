class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        #  https://stackoverflow.com/questions/3954530/how-to-make-heapq-evaluate-the-heap-off-of-a-specific-attribute
        heap = []  # create a max heap

        start = 0
        res = []

        for end in range(len(nums)):
            num = nums[end]
            heapq.heappush(heap, (-num, end))
            window_size = end - start + 1
            # print(heap)

            while window_size == k:
                res.append(-heap[0][0])
                window_start = nums[start]
                start += 1

                while heap and heap[0][1] < start:
                    heapq.heappop(heap)

                window_size = end - start + 1

        return res