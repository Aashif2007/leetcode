class Solution:
    def findRelativeRanks(self, score: list[int]) -> list[str]:
        order = sorted(range(len(score)), key=lambda i: score[i], reverse=True)
        result = [""] * len(score)

        medals = ["Gold Medal", "Silver Medal", "Bronze Medal"]

        for rank, index in enumerate(order):
            if rank < 3:
                result[index] = medals[rank]
            else:
                result[index] = str(rank + 1)

        return result
