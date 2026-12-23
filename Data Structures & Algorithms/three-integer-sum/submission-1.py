class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        complements = {}
        n = len(nums)

        for i in range(n):
            num = nums[i]
            complement = 0 - num
            if complement not in complements:
                complements[complement] = [i]
            else:
                complements[complement].append(i)
        
        output = []

        for key, val in complements.items():
            first_i = val[0]
            l = first_i + 1
            h = n - 1
            
            while l < h:
                pair_sum = nums[l] + nums[h]
                if pair_sum == key:
                    output.append([-key, nums[l], nums[h]])
                    l += 1
                    h -= 1
                    
                    while l < h and nums[l] == nums[l - 1]:
                        l += 1
                    
                    while l < h and nums[h] == nums[h + 1]:
                        h -= 1

                elif pair_sum < key:
                    l += 1
                else:
                    h -= 1

        
        return output