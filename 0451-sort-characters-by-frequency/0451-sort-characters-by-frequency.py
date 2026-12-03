from collections import Counter

class Solution:
    def frequencySort(self, s: str) -> str:
        counts = Counter(s)
        result = []

        for char, count in counts.most_common():
            result.append(char * count)

        return "".join(result)