class Solution:
    def fourSum(self, nums: List[int], target: int) -> List[List[int]]:

        # sort() and then skip duplicates by check previous num
        
        n = len(nums)
        nums.sort()
        res = []

        for i in range(n):
            # Skip duplicate values for the 1st element
            if i > 0 and nums[i] == nums[i-1]:
                continue
            x = nums[i]
            for j in range(i+1,n):

                # Skip duplicate values for the 2nd element
                if j > i+1 and nums[j] == nums[j-1]:
                    continue
                y = nums[j]

                l = j+1
                r = n-1
                while l < r:
                    total = x+y+nums[l]+nums[r]

                    if total == target:
                        res.append([x,y,nums[l],nums[r]])

                        # Skip duplicate values for the 3rd and 4th elements
                        while l+1 < r and nums[l] == nums[l+1]:
                            l += 1
                        while r-1 > l  and nums[r] == nums[r-1]:
                            r -= 1
                        
                        # Move both pointers inward to keep searching
                        l += 1
                        r -= 1

                    elif total < target:
                        l +=1
                    else:
                        r -= 1
        
        return res
                





        