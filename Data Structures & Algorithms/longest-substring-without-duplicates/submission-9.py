class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        slist = set()
        l = 0
        ans = 0


        for r in range(len(s)):
            while s[r] in slist:
                slist.remove(s[l])
                l+=1
            slist.add(s[r])
            ans = max(ans,r-l+1)

        return (ans)
        

