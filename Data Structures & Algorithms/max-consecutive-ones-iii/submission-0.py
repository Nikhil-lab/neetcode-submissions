class Solution:
    def longestOnes(self, nums: List[int], k: int) -> int:

        start = 0
        curSum = 0
        maxx = 0

        for end in range(len(nums)):
            curSum += nums[end]

            if end-start+1 - curSum > k:
                curSum -= nums[start]
                start += 1

            maxx = max(maxx,end-start+1)
        
        return maxx

        