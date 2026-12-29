class Solution:
    def topKFrequent(self, words: List[str], k: int) -> List[str]:
        d = {}
        for word in words:
            if word not in d:
                d[word] = 1
            else:
                d[word] += 1
        
        heap = [(-freq, word) for word, freq in d.items()]
        heapq.heapify(heap)
    
        output = []
        for i in range(k):
            output.append(heapq.heappop(heap)[1])

        return output