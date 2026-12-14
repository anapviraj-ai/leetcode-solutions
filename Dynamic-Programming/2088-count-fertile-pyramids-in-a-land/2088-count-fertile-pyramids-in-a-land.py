class Solution(object):
    def countPyramids(self, grid):
        """
        :type grid: List[List[int]]
        :rtype: int
        """
        m, n = len(grid), len(grid[0])
        if m < 2 or n < 3:
            return 0

        total = 0

        # 1. Regular pyramids (apex at top, expanding downward)
        prev = [0] * n
        for r in range(m - 1, -1, -1):
            curr = [0] * n
            for c in range(n):
                if grid[r][c] == 1:
                    if r == m - 1 or c == 0 or c == n - 1:
                        curr[c] = 1
                    else:
                        curr[c] = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                    if curr[c] > 1:
                        total += curr[c] - 1
            prev = curr

        # 2. Inverse pyramids (apex at bottom, expanding upward)
        prev = [0] * n
        for r in range(m):
            curr = [0] * n
            for c in range(n):
                if grid[r][c] == 1:
                    if r == 0 or c == 0 or c == n - 1:
                        curr[c] = 1
                    else:
                        curr[c] = 1 + min(prev[c - 1], prev[c], prev[c + 1])
                    if curr[c] > 1:
                        total += curr[c] - 1
            prev = curr

        return total