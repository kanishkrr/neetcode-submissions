class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        
        #another sliding window problem but this time, the window is fixed in length
        #we first turn s1 into a window, then run a sliding window over s2 of fixed length
        #if any permutations match, return True
        #if not, return False

        if len(s1)>len(s2):
            return False

        perm=Counter(s1)
        window=Counter()
        k=len(s1)

        for i in range(len(s1)):
            window[s2[i]]+=1

        if perm==window:
            return True

        for i in range(len(s1), len(s2)):
            window[s2[i]]+=1
            window[s2[i-k]]-=1

            if window==perm:
                return True

        return False

