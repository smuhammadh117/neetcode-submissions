class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        
        char = defaultdict(int)
        l = 0
        r = 0
        res = 0

        while r<len(s):
            char[s[r]] = 1 + char.get(s[r],0)
            
            if ((r-l+1) - max(char.values())) <= k:
                res = max(res,r-l+1)
            
            else:
                char[s[l]] -= 1
                l+=1
            
            r+=1

        return res
        

