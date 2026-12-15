#Given a string s consisting of lowercase English alphabets, reverse only the vowels present in it and return the resulting string.

#Examples:  Input: s = "geeksforgeeks"

def reverse_vowels(s):
    vowels = "aeiou"
    s = list(s)
    left = 0
    right = len(s) - 1
    while left < right:
        if s[left] not in vowels:
            left += 1
        elif s[right] not in vowels:
            right -= 1
        else:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
    return "".join(s)