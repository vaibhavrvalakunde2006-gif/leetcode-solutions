from functools import lru_cache
from typing import List


class Solution:
    def uniquePaths(self, grid: List[List[int]]) -> int:
        MOD = 10**9 + 7
        m, n = len(grid), len(grid[0])

        @lru_cache(None)
        def resolve(i, j, direction):
            # direction 0 = moving right
            # direction 1 = moving down

            if direction == 0:
                ni, nj, nd = i + 1, j, 1
            else:
                ni, nj, nd = i, j + 1, 0

            if ni >= m or nj >= n:
                return None

            if grid[ni][nj] == 1:
                return resolve(ni, nj, nd)

            return (ni, nj)

        dp = [[0] * n for _ in range(m)]
        dp[0][0] = 1

        for i in range(m):
            for j in range(n):
                if dp[i][j] == 0:
                    continue

                # Move right or down
                for d in (0, 1):
                    ni, nj = (i, j + 1) if d == 0 else (i + 1, j)

                    if ni >= m or nj >= n:
                        continue

                    if grid[ni][nj] == 1:
                        dest = resolve(ni, nj, d)
                    else:
                        dest = (ni, nj)

                    if dest is not None:
                        x, y = dest
                        dp[x][y] = (dp[x][y] + dp[i][j]) % MOD

        return dp[m - 1][n - 1]
