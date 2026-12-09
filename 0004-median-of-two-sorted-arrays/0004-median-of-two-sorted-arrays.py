class Solution(object):
    def findMedianSortedArrays(self, nums1, nums2):
        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: float
        """
        if len(nums1) > len(nums2):
            return self.findMedianSortedArrays(nums2, nums1)

        m, n = len(nums1), len(nums2)
        half_len = (m + n + 1) // 2
        low, high = 0, m
        inf = float("inf")

        while low <= high:
            i = (low + high) // 2
            j = half_len - i

            max_left1 = -inf if i == 0 else nums1[i - 1]
            min_right1 = inf if i == m else nums1[i]

            max_left2 = -inf if j == 0 else nums2[j - 1]
            min_right2 = inf if j == n else nums2[j]

            if max_left1 <= min_right2 and max_left2 <= min_right1:
                if (m + n) % 2 == 1:
                    return float(max(max_left1, max_left2))
                return (max(max_left1, max_left2) + min(min_right1, min_right2)) / 2.0
            elif max_left1 > min_right2:
                high = i - 1
            else:
                low = i + 1