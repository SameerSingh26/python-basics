#Given a string s consisting of upper-case and lower-case alphabets along with space characters ' ', return the length of the last word present in the string.
#Note: The string may contain trailing spaces.
#Examples :Input: s = "Geeks for Geeks" ,Output: 5

def lastWordLen(self , s):
    i = len(s) - 1
    count = 0
    while i >= 0 and s[i] == ' ':
        i -= 1
    while i >= 0 and s[i] != ' ':
        count += 1
        i -= 1
    return count