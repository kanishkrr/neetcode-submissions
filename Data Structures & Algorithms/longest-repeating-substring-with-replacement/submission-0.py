class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        left = 0
        seen = {}
        maxGap = 0

        for right, character in enumerate(s):

            seen[character] = seen.get(character, 0)+1
            
            while (right - left + 1 - max(seen.values())) > k:

                seen[s[left]] -= 1
                left += 1

            gap = right - left + 1

            maxGap = max(gap, maxGap)

        return maxGap


                

        