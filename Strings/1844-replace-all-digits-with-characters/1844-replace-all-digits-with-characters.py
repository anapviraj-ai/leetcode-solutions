class Solution(object):
    def replaceDigits(self, s):
        """
        :type s: str
        :rtype: str
        """
        res = list(s)
        for i in range(0, len(res) - 1, 2):
            res[i + 1] = chr(ord(res[i]) + int(res[i + 1]))
        return "".join(res)