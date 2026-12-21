class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l = 0
        r = len(heights)-1
        width = []
        area = min(heights[l],heights[r])*(r-l)
        

        while l < r:
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

            if area < (min(heights[l],heights[r])*(r-(l))):
                area = min(heights[l],heights[r])*(r-l)

        
        return area
            

       
