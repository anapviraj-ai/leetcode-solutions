class Solution(object):
    def minLights(self, lights):
        """
        :type lights: List[int]
        :rtype: int
        """
        n = len(lights)
        diff = [0] * (n + 1)

        # 1. Mark all existing bulb intervals using a difference array
        for i, v in enumerate(lights):
            if v > 0:
                left = i - v if i - v > 0 else 0
                right = i + v if i + v < n - 1 else n - 1
                diff[left] += 1
                diff[right + 1] -= 1

        # 2. Sweep left to right and greedily place new bulbs (radius 1 -> width 3)
        ans = 0
        lit = 0
        covered_until = -1

        for i in range(n):
            lit += diff[i]
            if lit == 0 and i > covered_until:
                ans += 1
                covered_until = i + 2

        return ans