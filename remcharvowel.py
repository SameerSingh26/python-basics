#Given string s containing only lowercase English alphabets, eliminate the vowels from the string that occur between two consonants (sandwiched between two immediately adjacent consonants). Return the new string.

#Examples:Input : s = "bab" ,Output : bb

def sandwichedVowel(self, s):
    vowels = "aeiou"
    result = ""
    for i in range(len(s)):
        if s[i] in vowels:
            if i > 0 and i < len(s) - 1:
                if (s[i] in vowels and
                    s[i-1] not in vowels and
                    s[i+1] not in vowels):
                    continue
        result += s[i]
    return result