class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        #use hashset
        hashset = set()
        for num in nums:
            if num not in hashset:
                hashset.add(num)
            else:
                return True
        return False
        