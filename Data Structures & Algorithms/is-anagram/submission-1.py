class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        s_d = {}
        t_d = {}
        for c in s:
            if c not in s_d:
                s_d[c] = 1
            else:
                s_d[c] += 1
        for c in t:
            if c not in t_d:
                t_d[c] = 1
            else:
                t_d[c] += 1
        s_keys = sorted(s_d.keys())
        t_keys = sorted(t_d.keys())
        for i in range(len(s_keys)):
            if s_keys[i] != t_keys[i] or s_d[s_keys[i]] != t_d[t_keys[i]]:
                return False
        return True