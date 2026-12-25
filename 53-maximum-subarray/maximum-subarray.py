class Solution:
    def maxSubArray(self, nums: list[int]) -> int:
        #Using Kadane's algorithm which is 0(n) time and 0(1) space
        #track best sum so far, best sum up until current item, current item, and max

        best_so_far = nums[0]
        best_up_until = nums[0]

        for i in range(1, len(nums)):
            best_up_until = max(best_up_until + nums[i], nums[i])
            best_so_far = max(best_up_until, best_so_far)

        return best_so_far
        


        # best_so_far = -2
        # best_up_until = 1
