class Solution:
    def maxProfit(self, prices: list[int]) -> int:
        min_price = float("inf")
        max_profit = 0

        for price in prices:
            if price < min_price:
                min_price = price
            profit_today = price - min_price
            if profit_today > max_profit:
                max_profit = profit_today
        return max_profit

def main():
    sol = Solution()
    prices = [7, 1, 2, 6, 4]
    print(sol.maxProfit(prices))

if __name__ == "__main__":
    main()