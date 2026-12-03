class Solution:

    def encode(self, strs: List[str]) -> str:

        final_string = ""

        for string in strs:

            l = len(string)

            final_string += str(l) + "#" + string

        return final_string

    def decode(self, s: str) -> List[str]:

        i = 0
        ans = []
        
        while i < len(s):

            j = i

            while s[j] != "#":
                j += 1

            length = int(s[i:j])
            string = s[j+1:j+1+length]
            ans.append(string)
            i = j+1+length

        return ans


        
