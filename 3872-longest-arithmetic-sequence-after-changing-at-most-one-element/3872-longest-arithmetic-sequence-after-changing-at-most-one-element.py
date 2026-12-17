
class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)

        left = [2] * n
        right = [2] * n

        left[0] = 1
        right[n - 1] = 1

        # Calculate left array
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1

        # Calculate right array
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1

        ans = max(left[n - 2], right[1]) + 1

        # Try replacing each middle element
        for i in range(1, n - 1):
            diff = nums[i + 1] - nums[i - 1]

            curr = max(left[i - 1], right[i + 1]) + 1

            if diff % 2 == 0:
                diff //= 2

                a = 1
                b = 1

                if i > 1 and nums[i - 1] - nums[i - 2] == diff:
                    a = left[i - 1]

                if i + 2 < n and nums[i + 2] - nums[i + 1] == diff:
                    b = right[i + 1]

                curr = max(curr, a + b + 1)

            ans = max(ans, curr)

        return ans

        