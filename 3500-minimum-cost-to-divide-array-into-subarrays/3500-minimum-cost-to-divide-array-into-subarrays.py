
class Solution:
    def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:

        n = len(nums)

        # Prefix sums
        preN = [0] * (n + 1)
        preC = [0] * (n + 1)

        for i in range(n):
            preN[i + 1] = preN[i] + nums[i]
            preC[i + 1] = preC[i] + cost[i]

        # DP array
        dp = [float('inf')] * (n + 1)
        dp[n] = 0

        # Calculate DP from right to left
        for i in range(n - 1, -1, -1):

            for j in range(i, n):

                # Cost of current subarray
                current = (preN[j + 1] + k) * (preC[j + 1] - preC[i])

                # Cost of remaining elements
                remaining = dp[j + 1] + k * (preC[n] - preC[j + 1])

                dp[i] = min(dp[i], current + remaining)

        return dp[0]
