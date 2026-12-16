#Given string s that is appended with a number at last. The task is to check whether the length of string excluding that number is equal to that number.
#Examples:Input:  s = "geeks5",Output: 1 

def isSame(self,s):
    i = len(s) - 1

    while i >= 0 and s[i].isdigit():
              i -= 1

    string_part = s[:i+1]
    number_part = s[i+1:]

    return int(len(string_part) == int(number_part))