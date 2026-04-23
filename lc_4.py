class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        m, n = len(nums1), len(nums2)
        l, r = 0, m
        while l <= r:
            n1_cut = (l + r) // 2
            n2_cut = (m + n + 1) // 2 - n1_cut
            #哨兵
            left1 =  nums1[n1_cut-1] if n1_cut > 0 else float('-inf')
            right1 = nums1[n1_cut] if n1_cut < m else float('inf')
            left2 =  nums2[n2_cut-1] if n2_cut > 0 else float('-inf')
            right2 = nums2[n2_cut] if n2_cut < n else float('inf')
            if left1 <= right2 and left2 <= right1:
                if (m + n) % 2 == 1:
                    return max(left1, left2)
                return (max(left1, left2) + min(right1, right2)) / 2
            elif left1 > right2:
                r = n1_cut - 1
            else:
                l = n1_cut + 1