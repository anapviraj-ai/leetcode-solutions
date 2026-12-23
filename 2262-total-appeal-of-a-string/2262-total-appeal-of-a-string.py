class Solution(object):
    def appealSum(self, s):
        """
        :type s: str
        :rtype: int
        """
        last_pos = [-1] * 26
        cur_appeal = 0
        total_appeal = 0

        for i, ch in enumerate(s):
            idx = ord(ch) - 97
            cur_appeal += i - last_pos[idx]
            last_pos[idx] = i
            total_appeal += cur_appeal

        return total_appeal
        