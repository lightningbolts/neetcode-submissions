class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        d = {}
        for i, n in enumerate(nums):
            if n not in d:
                d[n] = i
        for i in range(len(nums)):
            num = nums[i]
            if target - num in d and i != d[target - num]:
                if i < d[target - num]:
                    return [i, d[target - num]]
                else:
                    return [d[target - num], i]