class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        #edge case

        if len(s1) > len(s2):
            return False

        #sliding window problem, first we have to check what is contained within s1 itself

        stringOne = {}
        window = {}

        for character in s1:
            stringOne[character] = stringOne.get(character, 0)+1

        for i in range(len(s1)):
            window[s2[i]] = window.get(s2[i], 0)+1

        #lets check the start

        if stringOne == window:
            return True

        #now we have to loop from len(s1) until len(s2) -> make the change to the window at the start, then evaluate
        n = len(s1)
        for i in range(len(s1), len(s2)):
            window[s2[i]]=window.get(s2[i],0)+1
            window[s2[i-n]]-=1
            if window[s2[i-n]]==0:
                del window[s2[i-n]]

            if window == stringOne:
                return True

        return False



       

        



        