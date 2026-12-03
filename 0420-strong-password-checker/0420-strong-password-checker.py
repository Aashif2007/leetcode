class Solution:
    def strongPasswordChecker(self, password: str) -> int:
        n = len(password)

        missing = 3
        if any(c.islower() for c in password):
            missing -= 1
        if any(c.isupper() for c in password):
            missing -= 1
        if any(c.isdigit() for c in password):
            missing -= 1

        runs = []
        replacements = 0
        i = 0

        while i < n:
            j = i
            while j < n and password[j] == password[i]:
                j += 1

            length = j - i
            if length >= 3:
                runs.append(length)
                replacements += length // 3

            i = j

        if n < 6:
            return max(missing, 6 - n)

        if n <= 20:
            return max(missing, replacements)

        deletions = n - 20
        for length in runs:
            if deletions and length % 3 == 0:
                replacements -= 1
                deletions -= 1

        for length in runs:
            if deletions >= 2 and length % 3 == 1:
                replacements -= 1
                deletions -= 2

        replacements -= min(replacements, deletions // 3)

        return (n - 20) + max(missing, replacements)