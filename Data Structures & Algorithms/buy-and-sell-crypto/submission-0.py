class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # -- 1st attempt- O(n^2) time complexity --

        # max_profit = 0
        # for i in range(len(prices)):
        #     for j in range(i+1, len(prices)):
        #         current_profit = prices[j] - prices[i]
        #         if current_profit > max_profit:
        #             max_profit = current_profit

        # return max_profit

        # -- 2nd attempt - should be O(n) time complexity --
        min_price = prices[0]
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            else:
                profit = price - min_price
                if profit > max_profit:
                    max_profit = profit

        return max_profit
            



