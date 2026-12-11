class Solution(object):
    def canMakeSubsequence(self, s, t):
        """
        :type s: str
        :type t: str
        :rtype: bool
        """
        n, m = len(s), len(t)
        if n > m:
            return False

        # 0 replacements needed
        j = 0
        for ch in s:
            while j < m and t[j] != ch:
                j += 1
            if j == m:
                break
            j += 1
        else:
            return True

        INF = m + 1
        # pref_end[i] = smallest index in t where s[0..i-1] ends (-1 if i == 0)
        pref_end = [INF] * n
        pref_end[0] = -1
        t_idx = 0
        for i in range(1, n):
            while t_idx < m and t[t_idx] != s[i - 1]:
                t_idx += 1
            if t_idx == m:
                break
            pref_end[i] = t_idx
            t_idx += 1

        # suff_start[i] = largest index in t where s[i+1..n-1] starts (m if i == n - 1)
        suff_start = [-INF] * n
        suff_start[n - 1] = m
        t_idx = m - 1
        for i in range(n - 2, -1, -1):
            while t_idx >= 0 and t[t_idx] != s[i + 1]:
                t_idx -= 1
            if t_idx < 0:
                break
            suff_start[i] = t_idx
            t_idx -= 1

        # Need at least one index in t strictly between pref_end[i] and suff_start[i]
        for i in range(n):
            if pref_end[i] + 1 < suff_start[i]:
                return True

        return False