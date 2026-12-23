class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        result = []

        def helper(nums, subset, index):
            if index == len(nums):
                result.append(subset[:])
            else:
                subset.append(nums[index])
                helper(nums, subset, index + 1)
                subset.pop()
                helper(nums, subset, index + 1)
        
        helper(nums, [], 0)
        return result