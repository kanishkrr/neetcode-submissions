class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:

        #two pointer problem
        #set two pointers to the ends of the array
        #since its non-decreasing order - then set the while left < right loop
        #if the added sum is right, return it
        #if its too small, increase the left side, and vice versa
        #return once they meet on the values

        left, right = 0, len(numbers)-1

        while left < right:

            num = numbers[left] + numbers[right]

            if num == target:
                return [left+1, right+1]
            
            if num > target:
                right -= 1
            else:
                left += 1

                