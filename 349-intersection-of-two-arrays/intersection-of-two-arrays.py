class Solution:
    def intersection(self, nums1: list[int], nums2: list[int]) -> list[int]:
        common = set(nums1)
        res = []
        for num in nums2:
            if num in common:
                res.append(num)
                common.remove(num)

        return res
