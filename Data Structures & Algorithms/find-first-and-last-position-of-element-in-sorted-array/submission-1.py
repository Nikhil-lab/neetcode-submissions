class Solution:
    def searchRange(self, nums: List[int], target: int) -> List[int]:
        
        #striver second approach
        # https://www.youtube.com/watch?v=hjR1IYVx9lY
        n = len(nums)

        def first_occurance():
            first = -1
            l, r = 0, n-1

            while l <= r:
                mid = (l+r)//2

                if nums[mid] == target:
                    first = mid
                    r = mid - 1
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
            
            return first
        
        def last_occurance():
            last = -1
            l, r = 0, n-1

            while l <= r:
                mid = (l+r)//2

                if nums[mid] == target:
                    last = mid
                    l = mid + 1
                elif nums[mid] < target:
                    l = mid + 1
                else:
                    r = mid - 1
            return last
        
        first = first_occurance()
        if first == -1:
            return [-1,-1]
        last = last_occurance()
        return [first,last]

