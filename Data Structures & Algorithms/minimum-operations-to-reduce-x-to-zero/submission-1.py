class Solution:
    def minOperations(self, nums: List[int], x: int) -> int:
        
        #very hard to map to sliding window
        # backtracking or Dp takes exponential time (TLE)

        #neetcode

        target = sum(nums)-x #middle window after removing the edges
        max_window = -1

        start = 0
        curSum = 0
        n = len(nums)

        for end in range(n):
            curSum += nums[end]

            while start <= end and curSum > target:
                curSum -= nums[start]
                start += 1
            
            if curSum == target:
                max_window = max(max_window,end-start+1) # get the max window, so that we need to remove less edges
        
        return -1 if max_window == -1 else (n - max_window)



