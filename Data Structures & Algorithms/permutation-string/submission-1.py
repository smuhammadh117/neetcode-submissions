class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        s1h = {}

        for i in range(len(s1)):
            s1h[s1[i]] = 1 + s1h.get(s1[i],0)

        # print(s1h)


        s2h = {}
        window = len(s1)
        l = 0

        for r in range(0,len(s2)):

            s2h[s2[r]] = 1 + s2h.get(s2[r],0)
            
            
            if (r-l+1 > window):
                s2h[s2[l]] -= 1
                if s2h[s2[l]] == 0:
                    del s2h[s2[l]]
                l+=1

            if s1h==s2h:
                return True
        
        return False