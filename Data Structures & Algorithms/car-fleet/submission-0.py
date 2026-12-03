class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:

        cars = sorted(list(zip(position, speed)), reverse=True)

        stack = []

        for pos, sp in cars:

            arrival_time = (target - pos)/sp

            if not stack:
                stack.append(arrival_time)
            else:
                if arrival_time > stack[-1]:
                    stack.append(arrival_time)

        return len(stack)
        