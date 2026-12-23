class Solution:
    def maxArea(self, heights: List[int]) -> int:
        maxSoFar = 0
        l = 0
        r = len(heights) - 1
        while l < r:
            h1 = heights[l]
            h2 = heights[r]
            area = min(h1, h2) * (r - l)
            if area > maxSoFar:
                maxSoFar = area
            if h2 > h1:
                l += 1
            else:
                r -= 1
        return maxSoFar