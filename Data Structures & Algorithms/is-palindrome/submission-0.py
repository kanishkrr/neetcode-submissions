class Solution:
    def isPalindrome(self, s: str) -> bool:

        cleaned = "".join(char.lower() for char in s if char.isalnum())

        pointOne = 0
        pointTwo = len(cleaned)-1

        while pointTwo > pointOne:
            if cleaned[pointOne] != cleaned[pointTwo]:
                return False
            
            pointOne += 1
            pointTwo -= 1

        return True
        