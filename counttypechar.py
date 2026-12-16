#Given a string s, count the occurrence of the following in it.
#Lowercase characters
#Uppercase characters
#Special characters
#Numeric Values
#Note: There are no white spaces in the string.
##Input: s = "#GeeKs01fOr@gEEks07"
#Output: [5, 8, 4, 2]
#Explanation: There are 5 uppercase characters, 8 lowercase characters, 4 numeric characters and 2 special characters.

def count(self, s):
    lower = 0
    upper =0
    special = 0
    numeric = 0
    for char in s:
        if char.islower():
            lower += 1
        elif char.isupper():
            upper += 1
        elif char.isdigit():
            numeric += 1
        else:
            special += 1
    return [upper,lower,numeric,special]