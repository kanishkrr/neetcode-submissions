class Solution:
    def plusOne(self, digits: List[int]) -> List[int]:

        pointer = len(digits)-1

        while pointer >= 0 and digits[pointer]==9:
            digits[pointer]=0
            pointer -=1

        if pointer == -1:
            return [1]+digits

        digits[pointer]+=1
        return digits
        