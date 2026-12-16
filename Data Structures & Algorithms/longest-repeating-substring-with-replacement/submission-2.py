class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        window = {}
        left=0
        longest=0
        for right in range(len(s)): 
            window[s[right]]=window.get(s[right], 0)+1
            length = right-left+1

            while window and length - max(window.values()) > k:
                window[s[left]]-=1
                if window[s[left]]==0:
                    del window[s[left]]
                left+=1
                length = right-left+1

            validLength = right-left+1
            longest=max(validLength,longest)
        return longest

            