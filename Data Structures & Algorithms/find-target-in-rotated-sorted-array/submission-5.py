class Solution:
    def search(self, nums: List[int], target: int) -> int:
        n = len(nums)
        l = 0
        r = n - 1

        while l <= r:
            l_n = nums[l]
            r_n = nums[r]
            m = (l + r) // 2
            m_n = nums[m]

            if m_n == target:
                return m

            # left half is sorted
            if l_n <= m_n:
                if l_n <= target < m_n:
                    r = m - 1
                else:
                    l = m + 1
            else:
                if m_n <= target <= r_n:
                    l = m + 1
                else:
                    r = m - 1
        
        # now l > r
        return -1