class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        # in this we will use sliding window in which we will put s = f if price are low or equal or we will cheak for the max_profit

        # TC - O(n)

        s, f = 0,0
        max_profit = 0
        size = len(prices) 

        while f < size:
            if prices[s] < prices[f]:
                max_profit = max(max_profit, prices[f] - prices[s])
            else:
                s = f
            f += 1
        
        return max_profit
