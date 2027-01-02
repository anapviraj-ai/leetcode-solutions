class Solution(object):
    def secondHighest(self, s):
        """
        :type s: str
        :rtype: int
        """
        first = -1
        second = -1

        for ch in s:
            if '0' <= ch <= '9':
                d = ord(ch) - ord('0')
                if d > first:
                    second = first
                    first = d
                elif second < d < first:
                    second = d
                    if first == 9 and second == 8:
                        return 8

        return second