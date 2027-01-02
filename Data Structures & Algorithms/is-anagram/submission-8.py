class Solution:
    def isAnagram(self, s: str, t: str) -> bool:

        #loop through s
        #loop through t

        #store the counts of each as we loop through them

        #return true if the dicts are equal, and false if not 
        #edge case is length so check that first 

        if len(s) != len(t):
            return False

        ds, dt = {}, {}
        for c in s:
            ds[c] = ds.get(c, 0)+1
        for c in t:
            dt[c] = dt.get(c, 0)+1
        
        return ds == dt
