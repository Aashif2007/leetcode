class Solution:
    def finalPrices(self, prices: list[int]) -> list[int]:
        result = prices[:]

        for i in range(len(prices)):
            for j in range(i + 1, len(prices)):
                if prices[j] <= prices[i]:
                    result[i] -= prices[j]
                    break

        return result