class Solution(object):
    def kthDistinct(self, arr, k):
        """
        :type arr: List[str]
        :type k: int
        :rtype: str
        """
        freq = Counter(arr)
        
        for s in arr:
            if freq[s] == 1:
                k -= 1
                if k == 0:
                    return s
                    
        return ""