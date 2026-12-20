class Solution(object):
    def subArrayRanges(self, nums):
        n = len(nums)
        ans = 0
        min_stack = []
        max_stack = []

        for i in range(n + 1):
            cur = nums[i] if i < n else None

            while min_stack and (cur is None or nums[min_stack[-1]] >= cur):
                mid = min_stack.pop()
                left = min_stack[-1] if min_stack else -1
                ans -= nums[mid] * (mid - left) * (i - mid)
            min_stack.append(i)

            while max_stack and (cur is None or nums[max_stack[-1]] <= cur):
                mid = max_stack.pop()
                left = max_stack[-1] if max_stack else -1
                ans += nums[mid] * (mid - left) * (i - mid)
            max_stack.append(i)

        return ans