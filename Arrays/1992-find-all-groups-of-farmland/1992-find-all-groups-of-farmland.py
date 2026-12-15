class Solution(object):
    def findFarmland(self, land):
        """
        :type land: List[List[int]]
        :rtype: List[List[int]]
        """
        m, n = len(land), len(land[0])
        res = []

        for r1 in range(m):
            for c1 in range(n):
                # Found the top-left corner of an unvisited farmland group
                if land[r1][c1] == 1:
                    r2, c2 = r1, c1
                    
                    # Expand right to find the rightmost column
                    while c2 + 1 < n and land[r1][c2 + 1] == 1:
                        c2 += 1
                    
                    # Expand down to find the bottommost row
                    while r2 + 1 < m and land[r2 + 1][c1] == 1:
                        r2 += 1
                    
                    # Mark the entire rectangle as visited (0)
                    for r in range(r1, r2 + 1):
                        for c in range(c1, c2 + 1):
                            land[r][c] = 0
                            
                    res.append([r1, c1, r2, c2])
                    
        return res
        