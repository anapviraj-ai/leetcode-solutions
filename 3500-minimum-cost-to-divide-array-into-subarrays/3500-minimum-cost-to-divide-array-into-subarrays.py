from collections import deque

class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        
        # Store lines as (m, c) where y = m * x + c
        # m = -pref_cost[l], c = dp[l]
        dq = deque([(0, 0)])
        dp_r = 0
        
        # Returns True if line2 is never optimal between line1 and line3
        # Using cross-multiplication to avoid floating-point precision issues
        def is_bad(l1, l2, l3):
            # (c2 - c1) / (m1 - m2) >= (c3 - c2) / (m2 - m3)
            return (l2[1] - l1[1]) * (l2[0] - l3[0]) >= (l3[1] - l2[1]) * (l1[0] - l2[0])
        
        for r in range(1, n + 1):
            x = pref_num[r] + k
            
            # 1. Pop lines from the front that are no longer optimal for query x
            while len(dq) >= 2 and dq[0][0] * x + dq[0][1] >= dq[1][0] * x + dq[1][1]:
                dq.popleft()
                
            m_best, c_best = dq[0]
            dp_r = m_best * x + c_best + pref_num[r] * pref_cost[r] + k * total_cost
            
            # 2. Insert new line l = r into the back while maintaining the lower hull
            new_line = (-pref_cost[r], dp_r)
            while len(dq) >= 2 and is_bad(dq[-2], dq[-1], new_line):
                dq.pop()
            dq.append(new_line)
            
        return dp_r