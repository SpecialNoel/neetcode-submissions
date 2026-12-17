class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0 # buy day
        r = 1 # sell day
        maxP = 0 # max profit

        while r < len(prices):
            # Profitable: calculate current profit
            if prices[r] > prices[l]:
                profit = prices[r] - prices[l]
                # Update maxP if necessary
                maxP = profit if profit > maxP else maxP
            else:
                # Not profitable: don't buy in current buy day
                l = r # proceed to the next buy day
            r += 1 # proceed to the next sell day
        return maxP