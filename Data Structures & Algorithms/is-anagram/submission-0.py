class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        
        if len(s) != len(t):

            return False

        dict_s = {}

        dict_t = {}

        for char in s:

            if dict_s.get(char) == None:

                dict_s[char] = 1

            else: 

                dict_s[char] = dict_s.get(char) + 1

        for char in t:

            if dict_t.get(char) == None:

                dict_t[char] = 1

            else: 

                dict_t[char] = dict_t.get(char) + 1

        if dict_s == dict_t:
            return True
        else:
            return False