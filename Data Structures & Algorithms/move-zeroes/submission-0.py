class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        

        n = len(nums)
        cur = 0
        zero = 0

        while cur < n:
            if nums[cur] != 0:
                nums[zero],nums[cur] = nums[cur],nums[zero]
                cur += 1
                zero += 1
            else:
                cur += 1