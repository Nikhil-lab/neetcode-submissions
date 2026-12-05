class Solution:
    def removeDuplicates(self, nums: List[int]) -> int:

        # two pointers 
        # similar to move zeros
        unique = 0
        cur = 0
        n = len(nums)

        while cur < n:

            if nums[cur] == nums[unique]:
                cur += 1
            else:
                nums[cur],nums[unique+1] = nums[unique+1],nums[cur]
                unique += 1
                cur += 1
        
        return unique+1

        