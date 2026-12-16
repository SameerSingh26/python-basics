#You are given a string s. Remove all characters except the numeric characters from an alphanumeric string.

#Examples:Input: s = "AA1d23cBB4" ,Output: "1234". 
class Solution:
    def removeNonNumeric(self, s: str) -> str:
        result = ""
        for char in s:
            if char.isdigit():
              result += char
        return result


