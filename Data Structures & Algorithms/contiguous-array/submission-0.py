class Solution:
    def findMaxLength(self, nums: List[int]) -> int:

        #prefix sum
        
        for i,num in enumerate(nums):
            if num == 0:
                nums[i] = -1
        
        prefix = {0:-1}
        curSum = 0
        maxx = 0

        for i,num in enumerate(nums):
            curSum += num

            rem = curSum - 0
            if rem in prefix:
                maxx = max(maxx,i-prefix[rem])

            if curSum not in prefix:
                prefix[curSum] = i
        
        return maxx

            







