from collections import Counter

class Solution:
    def numRabbits(self, answers: list[int]) -> int:
        total = 0

        for rabbits, count in Counter(answers).items():
            group_size = rabbits + 1
            groups = (count + group_size - 1) // group_size
            total += groups * group_size

        return total