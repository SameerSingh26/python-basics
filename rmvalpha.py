#Given a string s, remove all characters except lowercase and uppercase alphabets (a-z and A-Z) and return the resulting string.

#If no alphabetic characters remain after removal, return an empty string.

#Examples:
#Input: s = "$Gee*k;s..fo, r'Ge^eks?"
#Output: "GeeksforGeeks"

def removeChars(self, s:str) -> str:
    result = ""
    for char in s:
        if char.isalpha():
            result += char
    return result