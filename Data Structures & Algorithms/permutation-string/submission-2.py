class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        #edge case
        if len(s1)>len(s2):
            return False

        #okay so its a fixed sliding window, we just check one at a time if its a permutation or not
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

            print(window)
            print(perm)

            if window==perm:
                return True

        return False

