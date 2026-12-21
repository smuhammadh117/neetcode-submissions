class Solution:
    def trap(self, height: List[int]) -> int:

     n = len(height)
     l = 0
     r = n-1

     L = height[l]
     R = height[r]

     ans = 0

     while l<r:
        if L<R:
            l+=1
            L = max(height[l],L)
            ans += L - height[l]
        else:
            r-=1
            R = max(height[r],R)
            ans += R - height[r]

     return ans

        