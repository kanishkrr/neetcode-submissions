class Solution:
    def isPalindrome(self, s: str) -> bool:

        pointOne = 0
        pointTwo = len(s)-1

        while pointTwo > pointOne:
            while not s[pointOne].isalnum() and pointOne < pointTwo:
                pointOne += 1

            while not s[pointTwo].isalnum() and pointOne < pointTwo:
                pointTwo -= 1

            if s[pointOne].lower() != s[pointTwo].lower():
                return False
            
            pointOne += 1
            pointTwo -= 1

        return True
        