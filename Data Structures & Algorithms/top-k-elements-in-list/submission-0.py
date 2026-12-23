class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}
        for n in nums:
            if n not in d:
                d[n] = 1
            else:
                d[n] += 1
        sorted_array_desc = sorted(d.items(), key=lambda item: item[1], reverse=True)
        output = []
        for i in range(k):
            output.append(sorted_array_desc[i][0])
        return output