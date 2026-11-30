class Solution:
    def checkRecord(self, n: int) -> int:
        mod = 10**9 + 7

     
        dp = [[0] * 3 for _ in range(2)]
        dp[0][0] = 1

        for _ in range(n):
            next_dp = [[0] * 3 for _ in range(2)]

            for absences in range(2):
                for lates in range(3):
                    ways = dp[absences][lates]

                    if ways == 0:
                        continue

                   
                    next_dp[absences][0] += ways

                    
                    if absences == 0:
                        next_dp[1][0] += ways

                   
                    if lates < 2:
                        next_dp[absences][lates + 1] += ways

            for a in range(2):
                for l in range(3):
                    next_dp[a][l] %= mod

            dp = next_dp

        return sum(sum(row) for row in dp) % mod