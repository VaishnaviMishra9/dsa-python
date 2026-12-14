
class Solution:
    def countPyramids(self, grid):
        m = len(grid)
        n = len(grid[0])

        def count_pyramids(arr):
            dp = [[0] * n for _ in range(m)]
            total = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):
                    if arr[i][j] == 1:
                        if i == m - 1 or j == 0 or j == n - 1:
                            dp[i][j] = 1
                        else:
                            dp[i][j] = 1 + min(
                                dp[i + 1][j - 1],
                                dp[i + 1][j],
                                dp[i + 1][j + 1]
                            )

                        total += dp[i][j] - 1

            return total

        normal = count_pyramids(grid)

        # Reverse the grid vertically to count inverse pyramids
        reversed_grid = grid[::-1]
        inverse = count_pyramids(reversed_grid)

        return normal + inverse
