class Solution:
    def subsets(self, nums: List[int]) -> List[List[int]]:
        output = []
        n = len(nums)
        nums.sort()

        if n == 0:
            return output

        def traverse(arr, i):
            output.append(list(arr))

            for j in range(i, n):
                # print(arr, output)
                num = nums[j]
                if arr:
                    if num in arr or num <= arr[-1]:
                        continue
                arr.append(num)
                traverse(arr, i + 1)
                arr.pop()

        traverse([], 0)

        return output