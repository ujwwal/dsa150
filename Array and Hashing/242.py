#242. Valid Anagram
#Given two strings s and t, return true if t is an anagram of s, and false otherwise.
import typing
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) == len(t):
            sorted_s = sorted(s)
            sorted_t = sorted(t)
            if sorted_s == sorted_t:
                return True
        return False
