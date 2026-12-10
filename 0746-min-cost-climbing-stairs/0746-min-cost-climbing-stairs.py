class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        dp=[0,0]
        for i in range(2,len(cost)+1):
            o1=dp[i-1]+cost[i-1]
            o2=dp[i-2]+cost[i-2]
            a=min(o1,o2)
            dp.append(a)
        return dp[len(cost)]
        