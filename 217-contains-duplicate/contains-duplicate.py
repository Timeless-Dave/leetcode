class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        #use hashset
        hashset = set()
        for num in nums:
            if num in hashset:
                return True
            hashset.add(num)
        return False
        