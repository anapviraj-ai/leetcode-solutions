class Solution:
    def longestSubarray(self, nums):
        n = len(nums)
        ans = 1
        pre = 0  # Length of the previous non-decreasing segment
        l = 0

        while l < n:
            r = l
            while r + 1 < n and nums[r] <= nums[r + 1]:
                r += 1

            length = r - l + 1
            ans = max(ans, min(n, length + 1))

            if l > 0 and (
                pre == 1
                or length == 1
                or (l >= 2 and nums[l - 2] <= nums[l])
                or (l + 1 < n and nums[l - 1] <= nums[l + 1])
            ):
                ans = max(ans, pre + length)

            pre = length
            l = r + 1

        return ans