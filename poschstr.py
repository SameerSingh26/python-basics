#Given a string s, return a string containing all characters present at even indices 
#(0, 2, 4, ...). The characters must appear in the same order as in the original string.

class Solution:
    def evenIndices(self, s):
        result = ""
        for i in range(len(s)):
            if i % 2 == 0:
                result += s[i]
        return result