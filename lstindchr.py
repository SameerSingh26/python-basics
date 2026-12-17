#Given a string s of size n and a character c, find the last index (0-based indexing) of c in s. If the character is not present, return -1. Both s and c contain only lowercase and uppercase English alphabets.
#Examples:Input: s = "Geeks", c = 'e' , Output: 2

def lastIndexChar(self , s, c):
    result = -1
    for i in range(len(s)):
        if s[i] == c:
            result = i
    return result