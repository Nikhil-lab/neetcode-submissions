class Solution:
    def singleNonDuplicate(self, nums: List[int]) -> int:
        
        #striver
        n = len(nums)
        #edge cases to make code cleaner
        if n == 1:
            return nums[0]
        
        if nums[0] != nums[1]:
            return nums[0]
        
        if nums[n-1] != nums[n-2]:
            return nums[n-1]
        
        l = 1
        r = n-2

        while l <= r:

            mid = (l+r)//2

            if nums[mid-1] != nums[mid] and nums[mid] !=  nums[mid+1]:      # nums[mid-1] < nums[mid] < nums[mid+1]:
                return nums[mid] 
    
            # we are standing in left half and the item is in right half, so eleminate left half
            if (mid % 2 == 1 and nums[mid-1] == nums[mid]) or (mid % 2 == 0  and nums[mid] == nums[mid+1]):  # (even,odd)
                l = mid+1
            else:
                r = mid-1
        
        return -1

