class Solution:
    def countDominantElements(self, nums: list[int]) -> int:
        n = len(nums)
        if n==1:
            return 1
        ans = 0
        for i in range(n):
            if i ==0:
                if nums[i] >= nums[i+1]:
                    ans += 1
            if i == n-1:
                if nums[i] >= nums[i-1]:
                    ans += 1
            if i!= 0 and i!= n-1:
                if 2*nums[i]>=nums[i-1]+nums[i+1]:
                    ans+= 1
        return ans


        