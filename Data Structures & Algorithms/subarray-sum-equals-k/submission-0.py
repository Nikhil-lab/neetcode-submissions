class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:

        #striver must watch 

        prefix = 0
        cnt = 0

        hashmap = defaultdict(int)
        hashmap[0] = 1 #very important

        for i in range(len(nums)):
            prefix += nums[i]
            rem = prefix - k
            cnt += hashmap[rem]
            hashmap[prefix] += 1
        
        return cnt


        