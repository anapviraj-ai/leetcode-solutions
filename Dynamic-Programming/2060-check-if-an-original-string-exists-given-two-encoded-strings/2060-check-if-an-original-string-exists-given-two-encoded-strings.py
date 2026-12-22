class Solution(object):
    def possiblyEquals(self, s1, s2):
        """
        :type s1: str
        :type s2: str
        :rtype: bool
        """
        n, m = len(s1), len(s2)
        memo = {}

        def dfs(i, j, diff):
            state = (i, j, diff)
            if state in memo:
                return memo[state]

            # Base case: both strings exhausted
            if i == n and j == m:
                return diff == 0

            # 1. Both point to letters and are aligned (diff == 0)
            if i < n and j < m and diff == 0 and s1[i].isalpha() and s2[j].isalpha():
                if s1[i] == s2[j]:
                    res = dfs(i + 1, j + 1, 0)
                else:
                    res = False
                memo[state] = res
                return res

            # 2. Consume a numeric chunk from s1 if s1 is behind or aligned (diff <= 0)
            if i < n and s1[i].isdigit() and diff <= 0:
                val = 0
                k = i
                while k < n and s1[k].isdigit():
                    val = val * 10 + int(s1[k])
                    if dfs(k + 1, j, diff + val):
                        memo[state] = True
                        return True
                    k += 1
                memo[state] = False
                return False

            # 3. Consume a numeric chunk from s2 if s2 is behind or aligned (diff >= 0)
            if j < m and s2[j].isdigit() and diff >= 0:
                val = 0
                k = j
                while k < m and s2[k].isdigit():
                    val = val * 10 + int(s2[k])
                    if dfs(i, k + 1, diff - val):
                        memo[state] = True
                        return True
                    k += 1
                memo[state] = False
                return False

            # 4. Consume a letter from s1 against s2's pending wildcard count (diff < 0)
            if i < n and s1[i].isalpha() and diff < 0:
                res = dfs(i + 1, j, diff + 1)
                memo[state] = res
                return res

            # 5. Consume a letter from s2 against s1's pending wildcard count (diff > 0)
            if j < m and s2[j].isalpha() and diff > 0:
                res = dfs(i, j + 1, diff - 1)
                memo[state] = res
                return res

            memo[state] = False
            return False

        return dfs(0, 0, 0)