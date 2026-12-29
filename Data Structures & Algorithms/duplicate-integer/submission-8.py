class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:

        #we can solve this by doing one loop through the array
        #for each element, check if it is in the set called seen
        #if it is, then a duplicate exists
        #if not we can add it into the set

        seen = set()

        for num in nums:

            if num in seen:

                return True

            else:

                seen.add(num)

        return False