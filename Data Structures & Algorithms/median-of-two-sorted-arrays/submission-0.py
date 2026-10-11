class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        from math import floor
        i = 0
        j = 0
        nums = []

        while i < len(nums1) and j < len(nums2):
            if nums1[i] < nums2[j]:
                nums.append(nums1[i])
                i += 1
                continue
            
            if nums1[i] > nums2[j]:
                nums.append(nums2[j])
                j += 1
                continue
            
            if nums1[i] == nums2[j]:
                nums.append(nums1[i])
                nums.append(nums2[j])
                i += 1
                j += 1
                continue
        
        # Merge the remaining elements
        while i < len(nums1):       
            nums.append(nums1[i])
            i += 1
        
        while j < len(nums2):
            nums.append(nums2[j])
            j += 1
        
        if len(nums)%2 == 1:
            return float(nums[((len(nums)+1)//2)-1])
        
        if len(nums)%2 == 0:
            a1 = nums[((len(nums)+1)//2)-1]
            a2 = nums[((len(nums)+1)//2)]

            return float((a1+a2)/2)

