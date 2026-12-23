class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        n = len(strs)
        d = {} # hash map; key represents alpha version of string
        # value represents array of strings

        # n -> num of strings in strs
        # m -> max length of each string
        # This loop is O(nmlog(m))
        for string in strs:
            sorted_str_d = {}
            for c in string:
                if c not in sorted_str_d:
                    sorted_str_d[c] = 1
                else:
                    sorted_str_d[c] += 1
            ssd_key = sorted(sorted_str_d.keys())
            sorted_str_arr = []
            for k in ssd_key:
                sorted_str_arr.append(k + str(sorted_str_d[k]))
            sorted_str = "".join(sorted_str_arr)
            
            # "suzzallo" -> "a1l2o1s1u1z2"
            
            # sorted_str = "".join(sorted(string)) Solution 1
            if sorted_str not in d:
                d[sorted_str] = [string]
            else:
                d[sorted_str].append(string)
        
        output = []

        # O(n)
        for k in d:
            val = d[k]
            output.append(val)
        
        return output
        
