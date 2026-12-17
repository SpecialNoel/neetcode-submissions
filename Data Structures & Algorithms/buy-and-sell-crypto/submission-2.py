class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        minBuy = prices[0] # lowest price to buy
        maxP = 0 # max profit

        # Basically, iterate through the list to 
        # find the maximum profit and the lowest buying price
        for sell in prices:
            # For each price, image it is the day we sell
            # Update maxP if selling in current day profit more than recorded
            maxP = max(maxP, sell - minBuy)
            # Update minBuy if we find a cheaper price to buy
            minBuy = min(minBuy, sell)
        return maxP