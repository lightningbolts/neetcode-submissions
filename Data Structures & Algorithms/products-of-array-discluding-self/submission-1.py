class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        prod_for = [1] * n
        prod_back = [1] * n
        prod_f = 1
        prod_b = 1

        for i in range(n):
            num_for = nums[i]
            prod_f *= num_for
            prod_for[i] = prod_f
            j = n - i - 1
            num_back = nums[j]
            prod_b *= num_back
            prod_back[j] = prod_b
        
        output = [1] * n
        
        for i in range(n):
            if i == 0:
                output[i] = prod_back[i + 1]
            elif i == n - 1:
                output[i] = prod_for[i - 1]
            else:
                output[i] = prod_back[i + 1] * prod_for[i - 1]
        
        return output