class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:

        #classic sliding window problem
        #we can use a dict as the counter of each letter
        #just iterate using a for loop, right is set as the index, and we create a new variable left set to 0
        #as you iterate, check if the right index character is already in seen (represents a duplicate value)
        #run a while loop to continuously eliminate the left index while the right index exists
        #after each run, add the right index into the counter and keep track of the length
        #return maxlength

        seen = set()
        maxLength=0
        left=0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left+=1

            seen.add(s[right])
            
            length=right-left+1
            maxLength=max(length,maxLength)

        return maxLength