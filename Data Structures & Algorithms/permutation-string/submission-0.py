class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        if len(s1) > len(s2):
            return False

        dictOne = {}
        window = {}
        windowLength = len(s1)

        for c in s1:
            dictOne[c] = dictOne.get(c, 0)+1

        for i in range(len(s1)):
            window[s2[i]] = window.get(s2[i], 0)+1

            if dictOne == window:
                return True

        for i in range(windowLength, len(s2)):

            window[s2[i]] = window.get(s2[i],0)+1

            if window[s2[i-windowLength]] == 1:
                window.pop(s2[i-windowLength])
            else:
                window[s2[i-windowLength]] -= 1
            
            if dictOne == window:
                return True

        return False

        



        