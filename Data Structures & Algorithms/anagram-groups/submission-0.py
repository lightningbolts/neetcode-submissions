class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        n = len(strs)
        d = {} # hash map; key represents alpha version of string
        # value represents array of strings

        for string in strs:
            sorted_str = "".join(sorted(string))
            if sorted_str not in d:
                d[sorted_str] = [string]
            else:
                d[sorted_str].append(string)
        
        output = []

        for k in d:
            val = d[k]
            output.append(val)
        
        return output
        
