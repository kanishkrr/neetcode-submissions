class Solution:
    def isPalindrome(self, s: str) -> bool:
        #first start by cleaning the array to make future job easier
        #set two pointers at the ends of the array
        #set a while loop and keep incrementing them closer to each other until they aren't equal or left is greater than right
        #if it ever breaks, return false, if not return true at the end

        cleaned = "".join(c.lower() for c in s if c.isalnum())

        left, right = 0, len(cleaned)-1

        while left <= right:
            if cleaned[left]==cleaned[right]:
                left+=1
                right-=1
            else:
                return False

        return True

