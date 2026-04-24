
class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        profit, max_profit = 0, 0
        buy = prices[0]

        for i in range(0, len(prices)-1):
            if buy > prices[i]:
                buy = prices[i]

            if prices[i+1] > prices[i]:
                profit = prices[i+1] - buy

            max_profit = max(profit, max_profit)

        return max_profit


prices = [7,1,5,3,6,4] #[7,6,4,3,1] 
# Output: 5    
res = Solution().maxProfit(prices)
print(res)
