class Solution:
    def containsNearbyDuplicate(self, nums: List[int], k: int) -> bool:

        start = 0
        freq = defaultdict(int)

        for end in range(len(nums)):
            num = nums[end]
            freq[num] += 1

            if freq[num] > 1:
                return True
            
            if end-start+1 >k:
                num = nums[start]
                start += 1
                freq[num] -= 1
        
        return False
        