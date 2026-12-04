class Solution:
    def mostWordsFound(self, sentences: list[str]) -> int:
        most = 0

        for sentence in sentences:
            word_count = len(sentence.split())
            most = max(most, word_count)

        return most