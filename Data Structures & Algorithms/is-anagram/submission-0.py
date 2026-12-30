class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t): return False
        
        char_arr = [0 for i in range(26)]

        for ch in s:
            index = ord(ch) - 97
            char_arr[index] += 1
        
        for ch in t:
            index = ord(ch) - 97
            char_arr[index] -= 1

        for x in char_arr:
            if x != 0:
                return False
        return True
