class Solution:
    def trap(self, height: List[int]) -> int:

        #in this problem, we use both forwardpass and backward pass to keep track of the highest wall size in both directions
        #by doing this, we know the largest wall to the left and right, as well as the size of the current wall
        #this can be used to calculate how much water is currently standing in each row
        #return that amount of water

        n = len(height)
        if n == 0:
            return 0

        maxLeft, maxRight = [0] * n, [0] * n

        # tallest wall from the left up to each spot
        maxLeft[0] = height[0]
        for i in range(1, n):
            maxLeft[i] = max(maxLeft[i - 1], height[i])

        # tallest wall from the right up to each spot
        maxRight[-1] = height[-1]
        for i in range(n - 2, -1, -1):
            maxRight[i] = max(maxRight[i + 1], height[i])

        # water above each spot = shorter of the two tallest walls - its own height
        total = 0
        for i in range(n):
            total += min(maxLeft[i], maxRight[i]) - height[i]

        return total

# Time: O(n) — three separate passes (added, not nested)
# Space: O(n) — two extra arrays of size n