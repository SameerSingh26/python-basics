#Given a string s, create a string with the first letter of every word in the string. The string s contains lower case
#  English alphabets and its words have a single space between them. 

#Examples: Input: s = "geeks for geeks"

def first_alphabet(self, s: str) -> str:
    words = s.split()
    result = []

    for word in words:
        result += word[0]

    return result