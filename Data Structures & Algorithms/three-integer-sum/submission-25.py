class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:

        nums_s = sorted(nums)

        k = 0
        l = k+1
        r = len(nums)-1
        ans = []

        while k < len(nums)-2:
            check_sum = nums_s[l] + nums_s[r] + nums_s[k]

            if check_sum == 0:
                ans.append([nums_s[k],nums_s[l],nums_s[r]])
                l += 1
                while nums_s[l-1]==nums_s[l] and l<r:
                    l += 1
            elif check_sum < 0:
                l += 1
            else:
                r -= 1
            
            if l==r:
                k += 1
                r = len(nums)-1
                
                while nums_s[k-1]==nums_s[k] and k<len(nums)-2:
                    k += 1
                l = k+1
                
        
        return ans
        


