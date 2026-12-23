class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        # have two arrays, pre_mul and post_mul, then multiply each of the ith value after to get the result
        # another thing is to use one array, then do the pre mul first, then post mul after it.

        prev = 1
        res = [1] * len(nums)
        for i in range(len(nums)):
            res[i] = prev
            prev *= nums[i]
        post = 1
        for i in range(len(nums)-1, -1, -1):
            res[i] *= post
            post *= nums[i]

        return res