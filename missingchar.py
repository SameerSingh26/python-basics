#Given a string s, find the missing characters required to make it a pangram (a sentence containing every letter of 
# the English alphabet at least once).

#Return all missing characters in lowercase and in lexicographical order. If the given string is already a pangram, return -1.

#Examples:Input: s = Abcdefghijklmnopqrstuvwxy ,Output: z

def missingPangram(self , s):
    alphabet = "abcdefghijklmnopqrstuvwxyz"
    s = s.lower()
    missing = ""
        
    for char in alphabet:
            if char not in s:
                missing += char
                
    return missing if missing else -1