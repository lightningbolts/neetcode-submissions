class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # d = {}

        # for num in nums:
        #     if num not in d:
        #         d[num] = 1
        #     else:
        #         d[num] += 1
        
        # d_items_sorted = sorted(d.items(), key=lambda x: x[1], reverse=True)

        # output = []

        # for i in range(k):
        #     output.append(d_items_sorted[i][0])
        
        # return output

        d = {}
        n = len(nums)

        for num in nums:
            if num not in d:
                d[num] = 1
            else:
                d[num] += 1
        
        bucket = [None] * (n + 1)
        
        for key in d:
            v = d[key]
            if bucket[v] == None:
                bucket[v] = [key]
            else:
                bucket[v].append(key)

        output = []
        count = 0
        index = n

        while count < k:
            val = bucket[index]
            if val != None:
                for v in val:
                    output.append(v)
                    count += 1     
            index -= 1
        
        return output


