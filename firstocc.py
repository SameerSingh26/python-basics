#Given two strings txt and pat, return the 0-based index of the first occurrence of 
#the substring pat in txt. If pat is not found, return -1.

class Solution:
    def strStr(self, txt: str, pat: str) -> int:

        for i in range(len(txt) - len(pat) + 1):

            if txt[i:i + len(pat)] == pat:
                return i

        return -1

