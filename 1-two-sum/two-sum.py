class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        # an array of the diff (traget - nums[i]), keys (positions)
        # lookup each complements of the values in diff and return their indices
        # [7:0, 2:1, -2:2, -4:3]
        # [2,7,11,15]
        res = {}
        for i in range(len(nums)):
            diff = target - nums[i]
            
            if nums[i] in res:
                return [i, res[nums[i]]]
            res[diff] = i


            # if nums[num] in diff:
            #     return [num, diff[nums[num]]]
            # else:
            #     diff[dif] = num

        # {7:0, 1:2, 3:-2, 4:-6}
