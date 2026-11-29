class Solution(object):
    def maxProfit(self, prices):
        profit=0
        i=0
        min_price=max(prices)+100
        for price in prices:
            if(price<min_price):
                min_price=price
            if(price-min_price>profit and price-min_price!=0):
                profit=price-min_price
        if(profit==0):
            return 0
        else:
            return abs(profit)
        