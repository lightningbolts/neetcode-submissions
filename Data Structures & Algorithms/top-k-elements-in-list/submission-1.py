class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d = {}

        for num in nums:
            if num not in d:
                d[num] = 1
            else:
                d[num] += 1
        
        d_items_sorted = sorted(d.items(), key=lambda x: x[1], reverse=True)

        output = []

        for i in range(k):
            output.append(d_items_sorted[i][0])
        
        return output