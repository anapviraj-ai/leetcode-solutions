class Solution(object):
    def maxProfit(self, n, edges, score):
        """
        :type n: int
        :type edges: List[List[int]]
        :type score: List[int]
        :rtype: int
        """
        # 1. Edge case: no dependencies -> sort scores ascending
        if not edges:
            score.sort()
            return sum(s * (i + 1) for i, s in enumerate(score))

        prereq = [0] * n
        for u, v in edges:
            prereq[v] |= (1 << u)

        # Layer 0: empty mask with profit 0
        # Using a dict skips all unreachable masks (huge speedup on dense DAGs)
        dp = {0: 0}
        node_bits = [1 << i for i in range(n)]

        for pos in range(1, n + 1):
            next_dp = {}
            for mask, curr_profit in dp.items():
                for i in range(n):
                    bit = node_bits[i]
                    if not (mask & bit) and (mask & prereq[i]) == prereq[i]:
                        nxt = mask | bit
                        val = curr_profit + score[i] * pos
                        if nxt not in next_dp or val > next_dp[nxt]:
                            next_dp[nxt] = val
            dp = next_dp

        return dp[(1 << n) - 1]