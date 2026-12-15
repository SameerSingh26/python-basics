#Given a string s. Your task is to remove the vowels from the string.
def removeVowels(s):
    vowels = "aeiouAEIOU"
    result = ""

    for char in s:
        if char not in vowels:
            result += char

    return result