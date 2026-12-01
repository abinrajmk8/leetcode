class Solution:
    def maxArea(self, heights: List[int]) -> int:
        l , r = 0 , len(heights) -1
        maxVol = 0


        while l < r:
            volume = (r-l) * min(heights[l],heights[r])
            if (heights[l] <  heights[r]):
                l += 1
            elif (heights[r] > heights[l]):
                r -= 1
            else:
                r -= 1
            maxVol = max(volume , maxVol)
        return maxVol
            
