class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        numss = sorted(nums)
        k = 0
        l = k+1
        r = len(numss) - 1
        
        ans = []

        while k < len(numss)-2:
 
            if numss[k]+numss[l]+numss[r] == 0:
                ans.append([numss[k],numss[l],numss[r]])  
                l += 1
                while l < r and numss[l] == numss[l-1]:
                    l += 1
                    
            elif numss[k]+numss[l]+numss[r] > 0:
                r -= 1
            elif numss[k]+numss[l]+numss[r] < 0:
                l += 1
            
            if l==r:
                k += 1

                while k < len(numss) - 2 and numss[k] == numss[k - 1]:  
                    k += 1

                l = k+1
                r = len(numss) - 1

        
        return ans
