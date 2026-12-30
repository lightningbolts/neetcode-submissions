class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        d = {}
        l = 0
        max_freq = 0
        max_len = 0
        for r in range(len(s)):
            # expand window
            c_r = s[r]
            d[c_r] = d.get(c_r, 0) + 1
            max_freq = max(max_freq, d[c_r]) 
            
            # shrink window if invalid
            if (r - l) + 1 - max_freq > k:
                d[s[l]] -= 1
                l += 1

            max_len = max(max_len, r - l + 1)
        
        return max_len