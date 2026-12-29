class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        #in order to check if two strings are anagrams, we can use two dicts to act as counters
        #if the dicts don't equal each other, they are not anagrams

        if len(s) != len(t):
            return False

        ds, dt = {}, {}
        for i in range(len(s)):
            ds[s[i]]=ds.get(s[i],0)+1
            dt[t[i]]=dt.get(t[i],0)+1

        return Counter(s)==Counter(t)

        return ds==dt