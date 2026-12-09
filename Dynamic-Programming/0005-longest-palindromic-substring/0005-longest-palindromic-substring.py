class Solution(object):
    def longestPalindrome(self, s):
        """
        :type s: str
        :rtype: str
        """
        if not s or len(s) == 1:
            return s

        best_start = 0
        best_end = 0

        def expand_around_center(left, right):
            while left >= 0 and right < len(s) and s[left] == s[right]:
                left -= 1
                right += 1
            return left + 1, right - 1

        for i in range(len(s)):
            # Odd-length palindrome centered at i
            l1, r1 = expand_around_center(i, i)
            if r1 - l1 > best_end - best_start:
                best_start, best_end = l1, r1

            # Even-length palindrome centered between i and i + 1
            l2, r2 = expand_around_center(i, i + 1)
            if r2 - l2 > best_end - best_start:
                best_start, best_end = l2, r2

        return s[best_start : best_end + 1]