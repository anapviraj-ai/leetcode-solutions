class Solution(object):
    def isPrefixString(self, s, words):
        """
        :type s: str
        :type words: List[str]
        :rtype: bool
        """
        i = 0
        n = len(s)

        for word in words:
            if not s.startswith(word, i):
                return False
            i += len(word)
            if i == n:
                return True

        return False
        