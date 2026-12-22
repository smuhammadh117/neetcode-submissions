class Solution:
    def maxProfit(self, prices: List[int]) -> int:

        pmin = prices[0]
        ans = 0

        for p in prices:
            ans = max(ans,p-pmin)
            pmin = min(p,pmin)

        return ans