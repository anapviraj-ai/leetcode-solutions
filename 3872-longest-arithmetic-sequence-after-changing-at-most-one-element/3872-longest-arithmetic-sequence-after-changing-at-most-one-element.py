class Solution(object):
    def longestArithmetic(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        if n <= 3:
            return n

        # diffs[k] = nums[k + 1] - nums[k] for k in [0, n - 2]
        diffs = [nums[i + 1] - nums[i] for i in range(n - 1)]

        # L[i]: longest arithmetic subarray ending at i
        # R[i]: longest arithmetic subarray starting at i
        L = [1] * n
        L[1] = 2
        for i in range(2, n):
            L[i] = L[i - 1] + 1 if diffs[i - 1] == diffs[i - 2] else 2

        R = [1] * n
        R[n - 2] = 2
        for i in range(n - 3, -1, -1):
            R[i] = R[i + 1] + 1 if diffs[i] == diffs[i + 1] else 2

        # Base answer: no change vs. replacing index 0 or index n - 1
        ans = max(L)
        if R[1] + 1 > ans:
            ans = R[1] + 1
        if L[n - 2] + 1 > ans:
            ans = L[n - 2] + 1

        # For each interior index i, consider:
        # 1) Extending left run ending at i - 1 or right run starting at i + 1 by 1
        # 2) Bridging nums[i - 1] and nums[i + 1] through a modified nums[i]
        for i in range(1, n - 1):
            if L[i - 1] + 1 > ans:
                ans = L[i - 1] + 1
            if R[i + 1] + 1 > ans:
                ans = R[i + 1] + 1

            span = nums[i + 1] - nums[i - 1]
            if (span & 1) == 0:  # even span -> exact integer common difference
                d = span >> 1
                left_len = L[i - 1] if (i >= 2 and diffs[i - 2] == d) else 1
                right_len = R[i + 1] if (i + 2 < n and diffs[i + 1] == d) else 1
                cand = left_len + 1 + right_len
                if cand > ans:
                    ans = cand

        return ans