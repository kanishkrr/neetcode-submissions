class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        #the key is to use a defaultdict for this since for each key, we hold a list of all the strings
        #we loop through the strings, use sorted function to sort the string --> this gives a same universal key for every anagram string
        #then we append the string into the default dict
        #at the end, add all the lists into a master list and return

        sublists = defaultdict(list)

        for string in strs:
            sublists["".join(sorted(string))].append(string)

        res = []

        for k, v in sublists.items():
            res.append(v)

        return res