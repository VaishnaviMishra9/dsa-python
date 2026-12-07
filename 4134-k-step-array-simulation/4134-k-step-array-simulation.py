class Solution:

  def simulateArray(self, nums: list[int], k: int) -> list[int]:
    n = len(nums)
    updated = nums.copy()

    while k > 0:
      updated = [0] * n
      for i in range(n):
        updated[i] = nums[i]
        if i > 0 and nums[i] > nums[i - 1]:
          updated[i] += 1
        if i < n - 1 and nums[i] <= nums[i + 1]:
          updated[i] -= 1
      nums = updated
      k -= 1

    return updated