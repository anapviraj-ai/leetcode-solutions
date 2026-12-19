class Solution(object):
    def isPrefixString(self, s, words):
        i = 0
        for word in words:
            if not s.startswith(word, i):
                return False
            i += len(word)
            if i == len(s):
                return True
        return False