class Solution:
    def splitArray(self, nums: list[int], k: int) -> int:
        
        #striver
        def checkSplit(maxx):
            cur = 0
            split = 1
            for num in nums:
                if cur + num <= maxx:
                    cur += num
                else:
                    split += 1
                    cur = num
            return split

        l = max(nums)
        r = sum(nums)

        while l <= r:
            mid = (l+r)//2

            splits = checkSplit(mid)

            if splits > k:
                l = mid+1
            else:
                r = mid-1
        return l


            