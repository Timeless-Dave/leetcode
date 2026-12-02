class Solution:
    def canConstruct(self, ransomNote: str, magazine: str) -> bool:


        #first edge case, len(ransonNot) !> len(magazine) else false
        #hashmap where each unique chars in ransomNote and magazine are the keys and their rel freq are the values.
        #whenever each of the values of the keys in ransonNote isn't equal or less than the one in magazine, it is false
        #if a key exists in ransom but not in magazine,that is false. loop through each string value of ransom and look it up in the dict(magazine)


        if len(ransomNote) > len(magazine):
            return False
        m = {}
        for char in magazine:
            if char not in m:
                m[char]= 1
            else:
                m[char] += 1
        for s in ransomNote:
            if s not in m or m[s] == 0:
                return False
            else:
                m[s] -= 1
        return True
            

        #Method 2
        # if len(ransomNote) > len(magazine):
        #     return False
        # r = {}
        # m = {}
        # for char in ransomNote:
        #     if char not in r:
        #         r[char] = 1
        #     else:
        #         r[char] += 1
        # for char in magazine:
        #     if char not in m:
        #         m[char]= 1
        #     else:
        #         m[char] += 1
        # for key in r:
        #     if key not in m:
        #         return False
        #     if r[key] > m[key]:
        #         return False
        # return True
