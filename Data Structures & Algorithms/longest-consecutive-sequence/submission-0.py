class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0
        if n == 1:
            return 1

        d = {} # frequency for bucket sort
        nums.sort() # regular first

        # nums = [2, 3, 4, 4, 5, 10, 20]
        max_so_far = 1
        seq = 1
        for i in range(1, n):
            num = nums[i]
            prev = nums[i - 1]
            if num == prev + 1:
                seq += 1
            elif num > prev + 1:
                seq = 1
            if seq > max_so_far:
                max_so_far = seq
        
        return max_so_far