class Solution(object):
    def minDeletion(self, s, k):
        """
        :type s: str
        :type k: int
        :rtype: int
        """
        # Count frequencies of each lowercase letter
        freq = [0] * 26
        for ch in s:
            freq[ord(ch) - ord('a')] += 1
        
        # Keep only characters that actually appear in s
        counts = [c for c in freq if c > 0]
        
        # If we already have at most k distinct characters, no deletions needed
        if len(counts) <= k:
            return 0
        
        # Sort frequencies ascending and remove the least frequent ones
        counts.sort()
        return sum(counts[:len(counts) - k])