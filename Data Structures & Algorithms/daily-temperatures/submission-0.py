class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        stack = []
        answer = [0]*len(temperatures)

        for i, day in enumerate(temperatures):

            while len(stack) > 0 and day > temperatures[stack[-1]]:

                answer[stack[-1]] = i - stack[-1]
                stack.pop()

            stack.append(i)

        return answer
        