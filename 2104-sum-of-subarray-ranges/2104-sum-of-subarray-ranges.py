class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        stack = []
        total = 0

        # Subarray minimums
        for i in range(n + 1):
            cur = nums[i] if i < n else None
            while stack and (cur is None or nums[stack[-1]] >= cur):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total -= nums[mid] * (mid - left) * (i - mid)
            stack.append(i)

        stack = []

        # Subarray maximums
        for i in range(n + 1):
            cur = nums[i] if i < n else None
            while stack and (cur is None or nums[stack[-1]] <= cur):
                mid = stack.pop()
                left = stack[-1] if stack else -1
                total += nums[mid] * (mid - left) * (i - mid)
            stack.append(i)

        return total