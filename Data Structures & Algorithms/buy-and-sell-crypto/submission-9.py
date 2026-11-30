class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        i = 0
        j = i + 1
        max_p = -math.inf

        while j < len(prices):
            buy, sell = prices[i], prices[j]
            max_p = max(max_p, sell - buy)
            if prices[i] > prices[j]:
                i = j
            j += 1
        
        return max_p if max_p >= 0 else 0