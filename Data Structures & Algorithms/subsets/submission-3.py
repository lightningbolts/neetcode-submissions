class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        n = len(nums)
        temp = []

        def traverse(i):
            if i >= len(nums):
                output.append(temp.copy())
                return
            temp.append(nums[i])
            traverse(i + 1)
            temp.pop()
            traverse(i + 1)

        traverse(0)

        return output