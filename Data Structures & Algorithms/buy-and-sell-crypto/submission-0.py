class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        left = 0
        profit = 0

        for right in range(len(prices)):
            if prices[left] > prices[right]:
                left = right
            else:
                earnings = prices[right] - prices[left]
                profit = max(profit, earnings)

        return profit