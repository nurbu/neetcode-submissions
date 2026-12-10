class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # 10 1 5 6 7 1 
        # 7 - 1 = 6
        # l r
        #profit = 5-1 = 4 -> 6 - 1 = 5 -> 7-1 = 6 -> 

        profit = 0
        l, r = 0, 1
        while r < len(prices):
            if prices[r] > prices[l]:
                profit = max(profit,prices[r]-prices[l])
            else:
                l = r 
            r += 1
        return profit
