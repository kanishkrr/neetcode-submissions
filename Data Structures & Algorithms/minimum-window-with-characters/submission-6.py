class Solution:
    def minWindow(self, s: str, t: str) -> str:
        #edge case 
        if len(t) > len(s):
            return ""

        res = [-1, -1]
        resLength = float('inf')
        window, countT = {}, {}

        for c in t:
            countT[c]=countT.get(c,0)+1

        have, need = 0, len(countT)


        left = 0
        for right in range(len(s)):
            c = s[right]
            window[c]=window.get(c,0)+1

            if c in countT and window[c]==countT[c]:
                have+=1
            
            while have == need:
                length = right-left+1
                if length < resLength:
                    resLength=length
                    res = [left, right]
                window[s[left]]-=1
                if s[left] in countT and window[s[left]] < countT[s[left]]:
                    have-=1
                left+=1
        
        return s[res[0]: res[1]+1]
            



            

        

                



        

        
        