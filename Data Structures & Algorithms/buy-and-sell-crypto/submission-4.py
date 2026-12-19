class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit = 0
        buy = math.inf
        for price in prices:
            buy = min(price, buy)
            profit = price - buy
            if profit > max_profit:
                max_profit = profit
        return max_profit