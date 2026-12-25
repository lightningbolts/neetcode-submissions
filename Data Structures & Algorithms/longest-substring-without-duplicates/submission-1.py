class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        d = {}
        max_so_far = 0
        prev = 0
        
        for i in range(len(s)):
            # i = 0, prev = 0, d = {a: 0}, max_so_far = 0-0+1
            # i = 1, prev = 0, d = {a: 0, b: 1}, max_so_far = 1-0+1
            # i = 2, prev = 1+1=2, d={a: 0, b: 2}, max_so_far = 2
            c = s[i]
            if c not in d:
                d[c] = i
            else:
                prev = max(d[c] + 1, prev)
                d[c] = i
            max_so_far = max(max_so_far, i - prev + 1)
        
        return max_so_far