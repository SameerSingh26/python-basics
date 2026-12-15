#Given a string s as input. Delete the characters at odd indices of the string and return the modified string.

def delete_alt(self,s):
    result = ""
    for i in range(len(s)):
        if i % 2 == 0:
            result += s[i]
    return result