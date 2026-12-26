class Solution:
    def findDuplicate(self, nums: List[int]) -> int:
        # d = {}
        # for num in nums:
        #     if num not in d:
        #         d[num] = 1
        #     else:
        #         return num
        
        # return -1

        nums.sort()
        for i in range(1, len(nums)):
            if nums[i] == nums[i - 1]:
                return nums[i]
        
        return -1