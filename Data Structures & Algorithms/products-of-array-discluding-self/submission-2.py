class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        #goal is to return the product of everything in front times everything behind
        #must run two passes prior, a forward pass and backward pass
        #forward pass calculates everything behind
        #backward pass calculates everything in front
        #store all the values in a new array and multiply forwardpass by backwardpass to get the value

        #have to do a forward and backward pass, and them multiply them times each other 

        #1, 2, 4, 6 --> 1, 1, 2, 8

        forward_pass, backward_pass = [1]*len(nums), [1]*len(nums)

        for i in range(len(nums)):
            if i == 0:
                continue

            forward_pass[i] = forward_pass[i-1]*nums[i-1]
        
        for i in range(len(nums)-1, -1, -1):

            if i == len(nums)-1:
                continue

            backward_pass[i] = backward_pass[i+1]*nums[i+1]

        answer = []

        for i in range(len(nums)):        
            answer.append(forward_pass[i]*backward_pass[i])

        return answer
        



        
        

        