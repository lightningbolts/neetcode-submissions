class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        l = 0
        r = n - 1
        
        while l < r:
            l_n = nums[l]
            r_n = nums[r]
            m = (l + r) // 2
            m_n = nums[m]

            if m_n > r_n:
                l = m + 1
            else:
                r = m
        
        return nums[r]