class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        left = 0
        maxLength = 0
        window = {}

        for right in range(len(s)):

            window[s[right]]=window.get(s[right],0)+1

            if window[s[right]]>1:

                while window[s[right]]>1:

                    window[s[left]] -= 1

                    if window[s[left]]==0:
                        del window[s[left]]

                    left += 1

            length = right - left + 1
            maxLength = max(length, maxLength)

        return maxLength



