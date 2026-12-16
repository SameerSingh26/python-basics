#Given a string s consisting only of English alphabets, transform each character by replacing it with the character present at the corresponding position in the reversed English alphabet. Thus, 'a' becomes 'z', 'b' becomes 'y', 'c' becomes 'x', and similarly 'z' becomes 'a'. Uppercase letters are also transformed in the same way while preserving their case. Return the resulting transformed string.

#Examples:Input: s = "Hello" Output: Svoo

def transformstring(self, s: str) -> str:
    result = ""
    for char in s:
        if char.islower():
            result += chr(ord('z') - (ord(char) - ord('a')))
        else:
            result += chr(ord('Z') - (ord(char) - ord('A')))


    return result