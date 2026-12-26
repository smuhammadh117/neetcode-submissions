class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        l = 0
        r = 0
        ans = 0
        char = defaultdict(int)

        while r<len(s):

            window = r-l+1
            char[s[r]] = 1 + char.get(s[r],0)
            

            if (window-max(char.values()))<=k:
                ans = max(ans,window)
            
            else:
                char[s[l]] -= 1
                l+=1
        
            r+=1

        return ans
        

