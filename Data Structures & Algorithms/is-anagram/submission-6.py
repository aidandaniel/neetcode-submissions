class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        totalS = 0
        totalT = 0
        for i in s:
            totalS += ord(i) **2
        for c in t: 
            totalT += ord(c) **2

        if totalT != totalS:
            return False
        return True
            