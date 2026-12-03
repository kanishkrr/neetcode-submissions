class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        forward_pass,backward_pass, answer = [1] * len(nums),[1] * len(nums),[]

        for i, n in enumerate(nums):
            if i == 0:
                forward_pass[i] = 1
            else:
                forward_pass[i] = forward_pass[i-1] * nums[i-1]

        for i in range(len(nums) - 1, -1, -1):
            if i == len(nums) - 1:
                backward_pass[i] = 1
            else: 
                backward_pass[i] = backward_pass[i+1]*nums[i+1]

        for i in range(len(nums)):
            answer.append(forward_pass[i] * backward_pass[i])

        return answer

        



        
        

        