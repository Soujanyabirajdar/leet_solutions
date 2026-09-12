class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        min_price = float('inf')
        max_profit = 0
        
        for price in prices:
            if price < min_price:
                min_price = price          # found a new best buying day
            elif price - min_price > max_profit:
                max_profit = price - min_price  # better selling opportunity
        
        return max_profit