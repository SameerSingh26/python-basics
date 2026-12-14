#Given two strings, s1 and s2. The task is to remove all characters that are common in both 
#strings and then combine the remaining characters from each string to form a new string.

#The characters that are not shared between the two strings should appear in the result in the same order as they appear 
# in their respective original strings.
#If no characters are left after removing the common characters, return "-1"

def concatenatedString(self,s1,s2):
        #code here
        set1 = set(s1)
        set2 = set(s2)

        common = set1 & set2

        result = ""

        for ch in s1:
            if ch not in common:
                   result = result + ch

        for ch in s2:
             if ch not in common:
                result += ch

        return result if result else "-1"
            