#Given a string, check if all its characters are the same or not.

#Examples:Input: s = "geeks"

def allcharacterssame(self,s):
    first = s[0]
    for char in s:
        if char != first:
            return False
    return True