class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:
        n = len(nums)
        total = 0.0
        for i in range(n):
            cur_min = nums[i]
            cur_max = nums[i]
            for j in range(i,n):
                if nums[j] < cur_min:
                    cur_min = nums[j]
                if nums[j] > cur_max:
                    cur_max = nums[j]
                total += cur_max/cur_min
        return total
        

        