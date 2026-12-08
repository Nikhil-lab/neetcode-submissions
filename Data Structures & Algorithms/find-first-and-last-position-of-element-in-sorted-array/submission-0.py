class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:

        # [lower_bound,upper_bound-1]
        n = len(nums)

        def lower_bound():
            l , r = 0,n-1

            while l <= r:
                mid = (l+r)//2

                if nums[mid] >= target:
                    #ans = mid
                    r = mid-1
                else:
                    l = mid+1

            return l
        
        def upper_bound():
            l, r = 0, n-1
            while l <= r:
                mid = (l+r)//2

                if nums[mid] > target: # only difference
                    #ans = mid
                    r = mid-1 
                else:
                    l = mid+1
                    

            return l

        lb = lower_bound()

        if lb == n or nums[lb] != target:
            return [-1,-1]
        
        return [lb,upper_bound()-1]
        