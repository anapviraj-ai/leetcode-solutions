class Solution(object):
    def minimumCost(self, nums, cost, k):
        """
        :type nums: List[int]
        :type cost: List[int]
        :type k: int
        :rtype: int
        """
        n = len(nums)
        
        # 1-indexed prefix sums for nums and cost
        pref_num = [0] * (n + 1)
        pref_cost = [0] * (n + 1)
        for i in range(n):
            pref_num[i + 1] = pref_num[i] + nums[i]
            pref_cost[i + 1] = pref_cost[i] + cost[i]
            
        total_cost = pref_cost[n]
        
        # dp[r] = min cost to divide the first r elements (nums[0..r-1])
        dp = [float('inf')] * (n + 1)
        dp[0] = 0
        
        for r in range(1, n + 1):
            pn_r = pref_num[r]
            pc_r = pref_cost[r]
            best = float('inf')
            
            for l in range(r):
                # Subarray is nums[l..r-1]
                # Contribution of nums prefix + extra k for starting a new subarray at l
                val = dp[l] + pn_r * (pc_r - pref_cost[l]) + k * (total_cost - pref_cost[l])
                if val < best:
                    best = val
            dp[r] = best
            
        return dp[n]