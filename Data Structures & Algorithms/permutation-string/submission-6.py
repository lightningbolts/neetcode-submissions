class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:        
        l_1 = len(s1)
        l_2 = len(s2)
        if l_1 > l_2:
            return False
        
        diff = {}
        for c in s1:
            if c not in diff:
                diff[c] = -1
            else:
                diff[c] -= 1
        
        l = 0
        r = l_1 - 1
        for i in range(r + 1):
            c = s2[i]
            if c not in diff:
                diff[c] = 1
            else:
                diff[c] += 1
            if diff[c] == 0:
                del diff[c]

        while r < l_2:
            if len(diff) == 0:
                return True
            if r + 1 == l_2:
                break

            r_c = s2[r + 1]
            l_c = s2[l]
            # print(diff, s2[l:r + 1], l, r, l_c, r_c)

            if l_c not in diff:
                diff[l_c] = -1
            else:
                diff[l_c] -= 1

            if r_c not in diff:
                diff[r_c] = 1
            else:
                diff[r_c] += 1
            
            if diff[r_c] == 0:
                del diff[r_c]
            if l_c in diff and diff[l_c] == 0:
                del diff[l_c]
            print(diff, s2[l:r + 1], l, r, l_c, r_c, "after else")

            if len(diff) == 0:
                return True

            l += 1
            r += 1

        return False