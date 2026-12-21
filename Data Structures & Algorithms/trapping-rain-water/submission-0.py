class Solution:
    def trap(self, height: List[int]) -> int:

        n = len(height)
        l = 0
        r = n - 1
        ans = 0
        L = height[l]
        R = height[r]
        

        while l<r:
            if (L < R):
                l += 1
                L = max(L,height[l])
                ans += L - height[l]
            else:
                r -= 1
                R = max(R,height[r])
                ans += R - height[r]
            
        return ans
            

        