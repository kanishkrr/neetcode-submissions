class Solution:
    def climbStairs(self, n: int) -> int:

        memory = {}

        def dynamicProgram(num):

            if num in memory:
                return memory[num]

            if num == 0:
                return 0

            if num == 1:
                return 1
            
            if num == 2:
                return 2

            memory[num] = dynamicProgram(num-1) + dynamicProgram(num-2)

            return memory[num]

        return dynamicProgram(n)
        