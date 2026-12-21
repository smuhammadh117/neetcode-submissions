class Solution:
    def maxArea(self, heights: List[int]) -> int:

        l = 0
        r = len(heights)-1
        width = []
        heights_s = sorted(heights)

        area = min(heights[l],heights[r])*(r-l)
        

        while l < r:
            if heights[l] < heights[r]:
                l += 1
            else:
                r -= 1

            if area < (min(heights_s[l],heights_s[r])*(r-(l))):
                area = min(heights[l],heights[r])*(r-l)

            elif area < (min(heights[l],heights[r])*((r)-l)):
                area = min(heights[l],heights[r])*(r-l)

            


        
        return area
            

       
