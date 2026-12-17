class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 2:
            return n

        L = [1] * n
        ld = [0] * n
        for i in range(1, n):
            d = nums[i] - nums[i - 1]
            if i >= 2 and ld[i - 1] == d:
                L[i] = L[i - 1] + 1
            else:
                L[i] = 2
            ld[i] = d

        R = [1] * n
        rd = [0] * n
        for i in range(n - 2, -1, -1):
            d = nums[i + 1] - nums[i]
            if i + 2 < n and rd[i + 1] == d:
                R[i] = R[i + 1] + 1
            else:
                R[i] = 2
            rd[i] = d

        ans = max(L)

        # Extend an existing subarray by 1 by replacing an adjacent element
        for i in range(n):
            if L[i] + 1 > ans:
                ans = min(n, L[i] + 1)
            if R[i] + 1 > ans:
                ans = min(n, R[i] + 1)

        # Replace nums[i] to bridge nums[i - 1] and nums[i + 1]
        for i in range(1, n - 1):
            span = nums[i + 1] - nums[i - 1]
            if span % 2 == 0:
                d = span // 2
                left_len = L[i - 1] if (i - 1 == 0 or ld[i - 1] == d) else 1
                right_len = R[i + 1] if (i + 1 == n - 1 or rd[i + 1] == d) else 1
                total = left_len + 1 + right_len
                if total > ans:
                    ans = total

        return ans
