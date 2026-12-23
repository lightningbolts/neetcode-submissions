class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        # nums.sort()
        # complements = {}
        # n = len(nums)

        # for i in range(n):
        #     num = nums[i]
        #     complement = 0 - num
        #     if complement not in complements:
        #         complements[complement] = [i]
        #     else:
        #         complements[complement].append(i)
        
        # output = []

        # for key, val in complements.items():
        #     first_i = val[0]
        #     l = first_i + 1
        #     h = n - 1
            
        #     while l < h:
        #         pair_sum = nums[l] + nums[h]
        #         if pair_sum == key:
        #             output.append([-key, nums[l], nums[h]])
        #             l += 1
        #             h -= 1

        #             while l < h and nums[l] == nums[l - 1]:
        #                 l += 1
                    
        #             while l < h and nums[h] == nums[h + 1]:
        #                 h -= 1

        #         elif pair_sum < key:
        #             l += 1
        #         else:
        #             h -= 1

        
        # return output
























        nums.sort()
        n = len(nums)
        print(nums)
        key = 0
        l = key + 1
        r = n - 1

        outputs = []

        while key < n - 2:
            key_comp = -nums[key]

            while l < r:
                l_elem = nums[l]
                r_elem = nums[r]

                if key_comp == l_elem + r_elem:
                    outputs.append([-key_comp, l_elem, r_elem])
                    l += 1
                    r -= 1
                    if l >= r:
                        break

                    while key_comp == nums[l] + nums[r] and nums[l - 1] == nums[l]:
                        l += 1
                    while key_comp == nums[l] + nums[r] and nums[r + 1] == nums[r]:
                        r -= 1

                elif key_comp < l_elem + r_elem:
                    r -= 1
                else:
                    l += 1
            
            key += 1
            if key >= n - 2:
                break
                
            while nums[key] == nums[key - 1] and key < l:
                key += 1

            l = key + 1
            r = n - 1
        
        return outputs






















