class Solution:
    def canJump(self, nums: list[int]) -> bool:
        maxFind = 0
        for i in range(len(nums)):
            if i > maxFind:
                return False
            maxFind = max(maxFind,i+nums[i])
        return True
        