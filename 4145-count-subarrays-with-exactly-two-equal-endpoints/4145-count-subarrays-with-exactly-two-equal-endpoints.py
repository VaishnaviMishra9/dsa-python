class Solution:
    def countSubarrays(self, nums: list[int]) -> int:
        seen = set()
        ans = 0
        velnoratis = nums[:]
        for num in velnoratis:
            if num in seen:
                ans += 1
            else:
                seen.add(num)
        return ans